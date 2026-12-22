// ngo_armor_pool.cpp -- LEVER 13 (FO-031): ARMOR IS EXTRA HEALTH, for everyone.
//
// Tefa, 2026-12-22: "Armor must now work as armor does in older video games, it gets depleted first, then health,
// tougher armor just means basically more extra health, degrades faster than armor does in [the game]".
// Decided the same day: the rule is for everyone (player, companions, enemies, creatures with armor values).
//
// Two parts, each proves itself in ngo_core_rules.log:
//
//  (a) ARMOR VALUES REDUCE NOTHING. Damage Resistance (actor value 18) and Damage Threshold (76) read 0 for every
//      actor. Done where a value is READ (the three actor classes' "current value" functions, in their function
//      tables), not inside the hit maths: in this list the hit maths is JIP LN's own function (its option
//      bIgnoreDTDRFix is on), which reads the two values the same way the game's would, so one change serves both.
//      Step order: 1 the value is read (OURS: 0) -> 2 the hit maths uses it -> 3 the hit is applied. Ours is at
//      step 1 of 3, before the value is used.
//
//  (b) THE POOL. Inside Actor::HitMe, at the one call that takes health for a hit (0x0089B287), the damage first
//      comes off the worn piece's condition; only what the piece cannot take goes on to health.
//      Step order: 1 hit maths (JIP's or the game's) -> 2 TTWVR's own HitMe hook -> 3 the game's HitMe up to the
//      health call -> 4 OURS -> 5 health taken -> 6 the game's / JIP's armor wear (which we switch off for this hit
//      by zeroing the hit record's wear field, so the piece is not worn twice). Ours is step 4, the value is used
//      at step 5. It measures the piece before, acts, measures again, and logs all of it.
//
// Not through here, so they still take health directly: falls, poison, radiation, chems, scripts.
// engine-research/2026-12-22-reader/ has the two notes with every address; docs/core-rules.md section 17 the rule.
#include "ngo_shared.h"

// ---- settings table: the rule (the numbers are PROPOSALS until Tefa sets them; "specifics later") ----
static const float POOL_PER_CONDITION    = 1.0f;   // health damage one point of a worn piece's condition stops
static const bool  HEAD_HITS_USE_HELMET  = true;   // the game's own pick: a head hit wears the helmet, any other the body armor
static const float NATURAL_POOL_PER_DT   = 10.0f;  // an actor that wears nothing (creatures, robots): pool per point of its own DT
static const float NATURAL_POOL_PER_DR   = 2.0f;   //   and per point of its own DR
static const bool  POOL_SCALED_BY_DIFFICULTY = true;   // the pool takes the damage as the difficulty setting scales it, like health does
static const int   NATURAL_SLOTS         = 1024;   // actors with a natural pool remembered at once (not saved: a load refills them)
static const int   LOG_HITS              = 300;    // hits written to the log in full after each load

// ---- settings table: the game (FalloutNV.exe 1.4.0.525) ----
static const DWORD HEALTH_CALL    = 0x0089B26B;    // HitMe: push attacker, fatigue, health; ecx = the actor hit; call [slot +0x338]
static const BYTE  HEALTH_CALL_BYTES[] = { 0x8B, 0x53, 0x08, 0x8B, 0x02, 0x50, 0x51, 0xD9, 0x45, 0x94, 0xD9, 0x1C, 0x24, 0x51,
                                           0xD9, 0x45, 0x98, 0xD9, 0x1C, 0x24, 0x8B, 0x4D, 0xE8, 0x8B, 0x11, 0x8B, 0x4D, 0xE8,
                                           0x8B, 0x82, 0x38, 0x03, 0x00, 0x00, 0xFF, 0xD0 };
static const DWORD HEALTH_CALL_PATCH = 0x0089B287; // its last 8 bytes: mov eax, [edx+0x338]; call eax
static const int   HEALTH_CALL_PATCH_SIZE = 8;
static const DWORD FN_WORN_ARMOR  = 0x0089D8B0;    // Actor::GetRandomWornArmor(helmet?) -> the worn piece, 0 = none
static const BYTE  WORN_ARMOR_BYTES[]  = { 0x55, 0x8B, 0xEC, 0x83, 0xEC, 0x08, 0x89, 0x4D, 0xF8 };
static const DWORD FN_ITEM_HEALTH = 0x004BCDB0;    // ItemChange::GetItemHealth(0 = points, 1 = per cent) -> float
static const BYTE  ITEM_HEALTH_BYTES[] = { 0x55, 0x8B, 0xEC, 0x83, 0xEC, 0x20, 0x89, 0x4D, 0xE8 };
static const DWORD FN_DIFFICULTY  = 0x008808A0;    // Actor::DifficultyLevelAdjustHealthModifier(value, attacker) -> value x multiplier
static const BYTE  DIFFICULTY_BYTES[]  = { 0x55, 0x8B, 0xEC, 0x83, 0xEC, 0x0C, 0x89, 0x4D, 0xF4 };
static const int   VT_DAMAGE_HEALTH    = 0x338 / 4;    // Actor virtual: DamageHealthAndFatigue(health, fatigue, attacker)
static const int   VT_DAMAGE_EQUIPMENT = 0x3C8 / 4;    // Actor virtual: DamageEquipment(piece, amount, 0)
static const DWORD HIT_BODY_PART = 0x10, HIT_ARMOR_WEAR = 0x28;   // the hit record's fields
static const int   BODY_PART_HEAD_A = 1, BODY_PART_HEAD_B = 2;
static const DWORD ACTOR_AV_OWNER = 0xA4, ACTOR_FORM_ID = 0x0C;
static const int   AV_DAMAGE_RESIST = 18, AV_DAMAGE_THRESHOLD = 76;
static const int   OWNER_SLOT_INT = 2, OWNER_SLOT_FLOAT = 3;      // the actor-value part's "current value", whole and exact
// the actor-value part's function table per actor class, and the two functions the game ships in those slots
// (tools/core_rules/reader/av_tables.py prints them from the program file)
struct OwnerTable { DWORD table, intFn, floatFn; const char* who; };
static const OwnerTable OWNER_TABLES[] = {
    { 0x0108418C, 0x00880580, 0x008805F0, "actor" },
    { 0x010869A4, 0x00880580, 0x008805F0, "character" },
    { 0x01086FE4, 0x008D4840, 0x008D4870, "creature" },
    { 0x0108A974, 0x0093AC20, 0x0093ACB0, "player" },
};
static const int   OWNER_TABLE_COUNT = sizeof(OWNER_TABLES) / sizeof(OWNER_TABLES[0]);
// which hit maths is at work (only looked at, never changed): the game's own bytes at these two spots
static const DWORD FN_REDUCE_DAMAGE = 0x009B5A30, WEAR_CALL = 0x0089D2FF;
static const BYTE  REDUCE_DAMAGE_BYTES[] = { 0x55, 0x8B, 0xEC, 0x81, 0xEC, 0xA8, 0x00, 0x00, 0x00 };
static const BYTE  WEAR_CALL_BYTES[]     = { 0x6A, 0x00, 0x8B, 0x4B, 0x08, 0x51, 0xD9, 0x41, 0x28 };

typedef int           (__fastcall* OwnerInt_t)(void* owner, void*, int av);
typedef float         (__fastcall* OwnerFloat_t)(void* owner, void*, int av);
typedef void*         (__fastcall* WornArmor_t)(void* actor, void*, unsigned char helmet);
typedef float         (__fastcall* ItemHealth_t)(void* piece, void*, unsigned char perCent);
typedef float         (__fastcall* Difficulty_t)(void* actor, void*, float value, void* attacker);
typedef void          (__fastcall* DamageEquipment_t)(void* actor, void*, void* piece, float amount, int zero);
typedef unsigned char (__fastcall* DamageHealth_t)(void* actor, void*, float health, float fatigue, void* attacker);

static bool g_valuesOff, g_poolOn, g_mathsLogged;
static int  g_hitsLogged;
struct Natural { DWORD id; float left; };
static Natural g_natural[NATURAL_SLOTS];

// ---- (a) armor values reduce nothing ----
static const OwnerTable* TableOf(void* owner)
{
    DWORD table = *(DWORD*)owner;
    for (const OwnerTable& t : OWNER_TABLES) if (t.table == table) return &t;
    return &OWNER_TABLES[1];     // a class of its own we did not patch cannot reach us; a character's functions are the base ones
}
static float TrueValue(void* actor, int av)      // what the game itself would say, past our gate
{
    void* owner = (char*)actor + ACTOR_AV_OWNER;
    return ((OwnerFloat_t)TableOf(owner)->floatFn)(owner, nullptr, av);
}
static int __fastcall OwnerIntGate(void* owner, void*, int av)
{
    if (av == AV_DAMAGE_RESIST || av == AV_DAMAGE_THRESHOLD) return 0;
    return ((OwnerInt_t)TableOf(owner)->intFn)(owner, nullptr, av);
}
static float __fastcall OwnerFloatGate(void* owner, void*, int av)
{
    if (av == AV_DAMAGE_RESIST || av == AV_DAMAGE_THRESHOLD) return 0.0f;
    return ((OwnerFloat_t)TableOf(owner)->floatFn)(owner, nullptr, av);
}
static bool ValuesOff()
{
    // all eight slots are the game's own, or nothing is written: a half-patched set would give some actors armor values
    for (const OwnerTable& t : OWNER_TABLES) {
        DWORD* slots = (DWORD*)t.table;
        if (slots[OWNER_SLOT_INT] != t.intFn || slots[OWNER_SLOT_FLOAT] != t.floatFn) {
            Log("lever 13 (a): the %s's value functions are not the game's own (0x%08X, 0x%08X): LEFT ALONE, DR and DT still count",
                t.who, slots[OWNER_SLOT_INT], slots[OWNER_SLOT_FLOAT]);
            return false;
        }
    }
    DWORD whole = (DWORD)&OwnerIntGate, exact = (DWORD)&OwnerFloatGate;
    for (const OwnerTable& t : OWNER_TABLES)
        if (!Write(t.table + OWNER_SLOT_INT * 4, &whole, 4) || !Write(t.table + OWNER_SLOT_FLOAT * 4, &exact, 4)) {
            Log("lever 13 (a): could not write the %s's table", t.who);
            return false;
        }
    return true;
}

// ---- (b) the pool ----
static Natural* NaturalOf(void* actor)          // an actor that wears nothing: its own DT and DR become a pool, once
{
    DWORD id = *(DWORD*)((char*)actor + ACTOR_FORM_ID);
    int at = (int)(id % NATURAL_SLOTS);
    for (int i = 0; i < NATURAL_SLOTS; i++) {
        Natural* n = &g_natural[(at + i) % NATURAL_SLOTS];
        if (n->id == id) return n;
        if (!n->id) {
            n->id = id;
            n->left = TrueValue(actor, AV_DAMAGE_THRESHOLD) * NATURAL_POOL_PER_DT + TrueValue(actor, AV_DAMAGE_RESIST) * NATURAL_POOL_PER_DR;
            if (n->left < 0) n->left = 0;
            return n;
        }
    }
    return nullptr;                              // the table is full: this actor has no pool until the next load
}

static void LogMathsOnce()      // looked at on the first hit, not at start-up: another add-on may patch after we load
{
    if (g_mathsLogged) return;
    g_mathsLogged = true;
    bool ownMaths = !memcmp((void*)FN_REDUCE_DAMAGE, REDUCE_DAMAGE_BYTES, sizeof(REDUCE_DAMAGE_BYTES));
    bool ownWear  = !memcmp((void*)WEAR_CALL, WEAR_CALL_BYTES, sizeof(WEAR_CALL_BYTES));
    Log("lever 13: first hit. Hit maths: %s. Armor wear step: %s (ours zeroes its number, so it does nothing either way). DR and DT: %s",
        ownMaths ? "the game's own" : "another add-on's (JIP LN's, when its bIgnoreDTDRFix is on)",
        ownWear ? "the game's own" : "another add-on's (JIP LN's)", g_valuesOff ? "read 0 for everyone" : "STILL COUNT");
}

static unsigned char __fastcall ArmorStep(void* actor, void* hit, float health, float fatigue, void* attacker)
{
    float out = health;
    if (hit && health > 0) {
        LogMathsOnce();
        bool player = actor == Player();
        float scale = 1.0f;
        if (POOL_SCALED_BY_DIFFICULTY) {
            scale = ((Difficulty_t)FN_DIFFICULTY)(actor, nullptr, 1.0f, attacker);
            if (!(scale > 0.0f)) scale = 1.0f;
        }
        float want = health * scale / POOL_PER_CONDITION;         // pool points this hit asks for
        int part = *(int*)((char*)hit + HIT_BODY_PART);
        bool head = HEAD_HITS_USE_HELMET && (part == BODY_PART_HEAD_A || part == BODY_PART_HEAD_B);
        WornArmor_t worn = (WornArmor_t)FN_WORN_ARMOR;
        ItemHealth_t condition = (ItemHealth_t)FN_ITEM_HEALTH;
        void* piece = worn(actor, nullptr, head);
        float before = 0, after = 0, taken = 0;
        const char* from = "nothing worn there";
        if (piece) {
            from = head ? "helmet" : "body armor";
            before = after = condition(piece, nullptr, 0);
            if (before > 0) {
                float ask = want < before ? want : before;
                // the actor's own "wear this piece": the 25 % message, the refresh of the actor's numbers, the perks
                // that change wear and the player's god mode all stay the game's
                ((DamageEquipment_t)(*(void***)actor)[VT_DAMAGE_EQUIPMENT])(actor, nullptr, piece, ask, 0);
                after = condition(piece, nullptr, 0);
                // the piece went down: the hit's share is stopped in full, whatever a perk made of the wear itself.
                // It did not go down (god mode, or a hit under one point): nothing is stopped.
                if (after < before) taken = ask;
            } else from = head ? "helmet, broken" : "body armor, broken";
        } else if (!player && !worn(actor, nullptr, 0) && !worn(actor, nullptr, 1)) {
            if (Natural* n = NaturalOf(actor)) {
                from = "its own hide";
                before = n->left;
                taken = want < before ? want : before;
                n->left = after = before - taken;
            }
        }
        float stopped = taken * POOL_PER_CONDITION / scale;        // back in the units of `health`
        if (stopped > health) stopped = health;
        out = health - stopped;
        *(float*)((char*)hit + HIT_ARMOR_WEAR) = 0;                // the later wear step of this same hit does nothing
        if (g_hitsLogged < LOG_HITS) {
            g_hitsLogged++;
            Log("lever 13: hit on %s %08X, body part %d: damage %.2f (x %.2f difficulty) -> %s %.1f -> %.1f, health takes %.2f",
                player ? "the player" : "actor", *(DWORD*)((char*)actor + ACTOR_FORM_ID), part, health, scale, from, before, after, out);
        }
    }
    return ((DamageHealth_t)(*(void***)actor)[VT_DAMAGE_HEALTH])(actor, nullptr, out, fatigue, attacker);
}

// At the patched spot ecx is the actor hit, the three numbers are on the stack, and ebx is HitMe's frame: [ebx+8] is
// the hit record. edx is free (the bytes we replace were its only reader), so the record rides in it.
static __declspec(naked) void ArmorStepThunk()
{
    __asm {
        mov edx, [ebx + 8]
        jmp ArmorStep
    }
}

void ArmorPoolReset()
{
    memset(g_natural, 0, sizeof(g_natural));
    g_hitsLogged = 0;
}

void ArmorPoolInstall()
{
    if (!Same(HEALTH_CALL, HEALTH_CALL_BYTES, sizeof(HEALTH_CALL_BYTES), "lever 13 (the health call of a hit)")
        || !Same(FN_WORN_ARMOR, WORN_ARMOR_BYTES, sizeof(WORN_ARMOR_BYTES), "lever 13 (the worn piece)")
        || !Same(FN_ITEM_HEALTH, ITEM_HEALTH_BYTES, sizeof(ITEM_HEALTH_BYTES), "lever 13 (a piece's condition)")
        || !Same(FN_DIFFICULTY, DIFFICULTY_BYTES, sizeof(DIFFICULTY_BYTES), "lever 13 (the difficulty multiplier)")) {
        Log("lever 13: OFF (armor works as the game ships it: DR and DT count, no pool)");
        return;
    }
    // (b) before (a): with the pool off, armor values must keep counting, or armor would do nothing at all
    BYTE patch[HEALTH_CALL_PATCH_SIZE] = { 0xE8, 0, 0, 0, 0, 0x90, 0x90, 0x90 };   // call ArmorStepThunk; 3 x nop
    *(LONG*)(patch + 1) = (LONG)((DWORD)&ArmorStepThunk - (HEALTH_CALL_PATCH + 5));
    g_poolOn = Write(HEALTH_CALL_PATCH, patch, HEALTH_CALL_PATCH_SIZE);
    if (!g_poolOn) { Log("lever 13: OFF, the health call could not be written"); return; }
    g_valuesOff = ValuesOff();
    Log("lever 13: on (a hit eats the worn piece's condition before health: 1 condition point stops %.2f damage, head hits use the helmet: %s, "
        "an actor wearing nothing has %.0f per DT + %.0f per DR; DR and DT %s)", POOL_PER_CONDITION, HEAD_HITS_USE_HELMET ? "yes" : "no",
        NATURAL_POOL_PER_DT, NATURAL_POOL_PER_DR, g_valuesOff ? "read 0 for everyone" : "STILL COUNT: part (a) is off");
}
