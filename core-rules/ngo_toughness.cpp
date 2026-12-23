// ngo_toughness.cpp -- LEVER 14 (FO-046): EVERY ARMOR ITS OWN MAX CONDITION, HELMETS TOUGH.
//                      LEVER 15 (FO-048): CREATURES TOUGHER, ROBOTS NEARLY INDESTRUCTIBLE EXCEPT TO ENERGY WEAPONS.
//
// Tefa, 2026-12-23: "we'll have different max conditions for different armor", "helmets will be tough armor so
// headshots won't come easy", "we beef creature stats up, robots even more - being nearly indestructable to normal
// weapons and need to be shot with energy weapons".
//
// BOTH ARE ON since Tefa said yes to all the numbers (2026-12-23); the two *_ON lines below switch them off again. Every
// armor and creature worked out: docs/toughness-proposal-lists.md, made by tools/core_rules/toughness_table.py, which
// reads the numbers out of THIS file, so the page and the game cannot drift apart.
//
// Done in memory, not in our plugin: nothing is copied out of anybody's records, so an update of TTW or a new mod's
// armor and creatures get the same rule by themselves.
//
// Lever 14, step order: 1 the records are loaded -> 2 OURS, once: each armor's max condition is worked out from its
// own numbers and written -> 3 items are made and worn -> 4 lever 13 takes hits off the condition.
// Lever 15, step order: 1 hit maths -> 2 lever 13 (armor takes its part) -> 3 OURS: what is left for a creature is
// made smaller -> 4 health taken. It lowers the damage instead of raising the health number, so the health bar, the
// scripts that ask for a creature's health and old saves see what they always saw.
#include "ngo_shared.h"
#pragma warning(disable : 4127)     // the two switches are constants on purpose

// ---- settings table: the rule (agreed by Tefa 2026-12-23) ----
static const bool  ARMOR_CONDITION_ON = true;
static const bool  CREATURES_ON       = true;
static const float BODY_PER_DT = 15.0f, BODY_PER_DR = 4.0f;     // body armor: points of condition per point of the armor's own DT and DR
static const float HEAD_PER_DT = 40.0f, HEAD_PER_DR = 25.0f;    // helmets and hats: many more, so a headshot does not come easy
static const float POWER_ARMOR_TIMES = 2.0f;
static const float KEPT_LEAD         = 0.5f;    // an armor that is sturdier today than this sum keeps this share of its lead ...
static const float MOST_TIMES        = 2.0f;    // ... but never ends above this many times the sum
static const int   UNBREAKABLE_FROM  = 9000;    // a condition from here up is the makers' "never breaks" trick: no lead is kept
static const int   LEAST_CONDITION   = 10, CONDITION_STEP = 5;
static const float CREATURE_TIMES    = 1.5f;    // every creature: this many times as hard to kill ...
static const float TIMES_PER_DT      = 0.05f;   // ... plus this for each point of its own DT (which reduces nothing any more: lever 13)
static const float ROBOT_TIMES       = 1.0f;    // robots against ENERGY weapons (plus the same per point of DT)
static const float ROBOT_NORMAL_TIMES = 10.0f;  // robots against everything else: this many times harder again

// ---- settings table: the game (FalloutNV.exe 1.4.0.525) ----
static const DWORD FORM_MAP = 0x011C54C0;       // every record by id: +4 number of chains, +8 the chains; a link is next, id, record
static const DWORD MAP_CHAINS = 0x04, MAP_TABLE = 0x08;
static const DWORD FORM_TYPE = 0x04;
static const BYTE  TYPE_ARMOR = 0x18;
static const DWORD ARMOR_HEALTH_VTABLE = 0x0102A59C;            // what the armor's constructor stores at its condition part
static const DWORD ARMOR_HEALTH_PART = 0x68, ARMOR_CONDITION = 0x6C, ARMOR_SLOTS = 0x74, ARMOR_KIND = 0x78, ARMOR_DR = 0x178, ARMOR_DT = 0x17C;
static const DWORD SLOT_BODY = 0x4, SLOT_HEAD = 0x1 | 0x2 | 0x200 | 0x400 | 0x4000;   // head, hair, headband, hat, mask
static const BYTE  KIND_POWER = 0x20;
static const DWORD ACTOR_BASE_FORM = 0x20, CREATURE_KIND = 0x12C;
static const signed char KIND_ROBOT = 6;
static const DWORD HIT_WEAPON = 0x30, WEAPON_SKILL = 0x15C, WEAPON_RESIST = 0x16C;     // RESIST: which actor value resists this weapon's damage
static const int   SKILL_ENERGY = 34, SKILL_EXPLOSIVES = 35, RESIST_ENERGY = 60, AV_DAMAGE_THRESHOLD = 76;
static const DWORD CHAINS_SANE = 0x100000, ARMOR_EXPECTED = 500;

int ConditionFor(float dt, float dr, bool head, bool power, int now)
{
    float sum = head ? dt * HEAD_PER_DT + dr * HEAD_PER_DR : dt * BODY_PER_DT + dr * BODY_PER_DR;
    if (power) sum *= POWER_ARMOR_TIMES;
    float made = sum;
    if (now > sum && now < UNBREAKABLE_FROM) made = sum + (now - sum) * KEPT_LEAD;
    if (made > sum * MOST_TIMES) made = sum * MOST_TIMES;
    int whole = (int)(made / CONDITION_STEP + 0.5f) * CONDITION_STEP;
    return whole < LEAST_CONDITION ? LEAST_CONDITION : whole;
}

void ArmorConditions()      // once, after the data is loaded and before any save
{
    if (!ARMOR_CONDITION_ON) { Log("lever 14: switched off (every armor keeps the max condition its maker gave it)"); return; }
    char* map = *(char**)FORM_MAP;
    DWORD chains = map ? *(DWORD*)(map + MAP_CHAINS) : 0;
    void*** table = map ? *(void****)(map + MAP_TABLE) : nullptr;
    if (!table || !chains || chains > CHAINS_SANE) { Log("lever 14: OFF, the list of records is not where it should be (%u chains)", chains); return; }
    int seen = 0, changed = 0, odd = 0, unbreakable = 0;
    for (DWORD i = 0; i < chains; i++)
        for (void** link = table[i]; link; link = (void**)link[0]) {
            char* form = (char*)link[2];
            if (!form || *(BYTE*)(form + FORM_TYPE) != TYPE_ARMOR) continue;
            if (*(DWORD*)(form + ARMOR_HEALTH_PART) != ARMOR_HEALTH_VTABLE) { odd++; continue; }
            seen++;
            DWORD slots = *(DWORD*)(form + ARMOR_SLOTS);
            int now = *(int*)(form + ARMOR_CONDITION);
            bool body = (slots & SLOT_BODY) != 0;
            if ((!body && !(slots & SLOT_HEAD)) || now <= 0) continue;       // Pip-Boys, glasses, quest pieces that are meant to be broken
            float dr = *(short*)(form + ARMOR_DR) / 100.0f, dt = *(float*)(form + ARMOR_DT);
            int made = ConditionFor(dt, dr, !body, (*(BYTE*)(form + ARMOR_KIND) & KIND_POWER) != 0, now);
            if (now >= UNBREAKABLE_FROM) unbreakable++;
            if (made != now) { *(int*)(form + ARMOR_CONDITION) = made; changed++; }
        }
    Log("lever 14: %d armors read, %d got a new max condition, %d of them were unbreakable, %d not understood%s", seen, changed, unbreakable, odd,
        seen < (int)ARMOR_EXPECTED ? "  !! far fewer than the list holds: something is wrong" : "");
}

// Energy weapons by skill, and the explosives whose own damage is energy: plasma grenades and mines (Tefa 2026-12-23).
// Asked of the weapon itself, not of a list of names, so a new mod's plasma grenade follows by itself. Pulse grenades and
// mines say "EMP" there and stay normal: their harm to robots is an effect of its own, which does not pass through here [inferred-static].
static bool IsEnergyWeapon(const char* weapon)
{
    if (!weapon) return false;
    int skill = *(const int*)(weapon + WEAPON_SKILL);
    return skill == SKILL_ENERGY || (skill == SKILL_EXPLOSIVES && *(const int*)(weapon + WEAPON_RESIST) == RESIST_ENERGY);
}

float DamageShare(void* actor, void* hit, const char** why)     // what part of a hit's damage a creature really takes
{
    *why = "";
    if (!CREATURES_ON || !IsCreature(actor)) return 1.0f;
    char* base = *(char**)((char*)actor + ACTOR_BASE_FORM);
    if (!base) return 1.0f;
    float dt = TrueValue(actor, AV_DAMAGE_THRESHOLD);
    if (!(dt > 0)) dt = 0;
    if (*(signed char*)(base + CREATURE_KIND) != KIND_ROBOT) { *why = "creature"; return 1.0f / (CREATURE_TIMES + dt * TIMES_PER_DT); }
    bool energy = IsEnergyWeapon(*(char**)((char*)hit + HIT_WEAPON));
    *why = energy ? "robot, energy weapon" : "robot, normal weapon";
    return 1.0f / ((ROBOT_TIMES + dt * TIMES_PER_DT) * (energy ? 1.0f : ROBOT_NORMAL_TIMES));
}
