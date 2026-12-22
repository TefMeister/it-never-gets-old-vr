// ngo_core_rules.cpp -- the core rules of our Fallout that records cannot carry.   [ID FO-029 FO-030 FO-034 FO-038]
//
// Rules: docs/core-rules.md section 10. The plugin "It Never Gets Old - Core Rules.esp" carries the settings and the
// three perks; this add-on carries the rest. Every lever below says WHERE in the game's own order it runs, checks that
// the bytes it is about to change are still the game's own (another add-on there = left alone and logged, never
// forced), and logs the number before and after, so one run proves it. Read off fnv_decomp (momusdigital, CC0) and an
// unpacked FalloutNV.exe 1.4.0.525 with tools/core_rules/exe.py. Everything here is [compile-verified] only.
//
// LEVER 1  SPECIAL 0 really counts.  The game clamps a SPECIAL stat to 1..10 in ONE place (ActorValue::ClampValue,
//          0x0066F190), and the floor of 1 is a flag (0x8000) on the stat's info object. We clear that flag on the
//          seven stats: data, no code change. Runs before every reader (carry weight, health, action points, melee
//          damage all go through the clamp), so 0 is 0 everywhere. For every actor, not only the player.
//          The SPECIAL point screen has a floor of its own for the number it SHOWS (push 1 at 0x007545FE): 1 -> 0.
// LEVER 2  Skill points per level-up = 6.  LevelUpMenu::Create: step 1 the game's sum (0x00648BC0), step 2 the perk
//          adjustment (Educated; CALL at 0x00784F01), step 3 the result is stored. We take the place of step 2 and
//          write 6: after the sum, in place of the perk, before the store.
// LEVER 3  No tag skills; the two start screens give 3 SPECIAL points.  Every script command that opens the tag or
//          SPECIAL point screen ends in ONE function (0x007062A0; 8 CALLs). We stand in front of all 8: "set tag
//          skills" (G.O.A.T., Doc Mitchell) becomes "add 3 SPECIAL points", once per character; "add a tag skill"
//          (Lonesome Road, the Tag! perk) does nothing; "add SPECIAL points" passes.
// LEVER 4  SPECIAL starts at 0.  The baby book and the Vigor Tester are script commands; we take their slot in the
//          command table (data), so the screen never opens, and set the seven stats to 0 instead, once per character,
//          then hold them at 0 for a few seconds in case the start script writes 5s after calling the screen.
// LEVER 5  One SPECIAL point per level-up.  Main loop: the level went up by n -> n points wait; when no menu is open,
//          the game's own "add SPECIAL points" screen opens with them. Runs after the level-up screen has closed.
//          Points count as given only by what the stats ROSE while the screen was up: a screen closed any other way
//          loses nothing, it comes again.
// LEVER 6  Skill ceiling 10 x governing stat (and never over 100).  Main loop, after every writer (level-up screen,
//          quests, bobbleheads, the console): what stands above the ceiling is moved to a bank for that skill and
//          comes back by itself when the stat rises. Nothing is lost, nothing can pass the ceiling.
//          The stat here is the player's own points PLUS the world's points (lever 9).
// LEVER 7  A book at a full skill waits unused.  The game's own check before teaching ("skill under 200", 0x00515131)
//          becomes ours ("skill under its ceiling"): at the ceiling the game takes its own "do not teach" path.
// LEVER 8  The player's skills start at 0, and only the player's.  The game works a skill out as "base + stat x 2 +
//          luck / 2 (+ tag bonus)" in ONE function (AiFormulas::AVDeriveSkill, 0x00643C90; 4 CALLs, all taken), and
//          for the player it does so on EVERY read: step 1 that sum, step 2 the player's own points are added
//          (level-ups, books), step 3 boosts. We stand at step 1 and answer 0 when the one asking is the player;
//          everyone else gets the game's own sum untouched. Nothing after step 1 writes the sum again, and because
//          it is worked out on every read a later change of a stat cannot bring the points back.
//          (Until 2026-12-22 the plugin did this with the formula's settings; non-player characters are MADE from
//          the same settings, so every one of them read 0. F-513.)
// LEVER 9  A world point for a full stat becomes a free point (FO-036).  Bobbleheads, implants, the spine and the
//          ant perk are lasting abilities (like Nerd Rage: the game does NOT count them as permanent), so they are
//          counted by name from the player's ability list. Main loop, after every writer: where the player's own
//          points + the world's points pass 10, the surplus is taken off the player's own points and waits as free
//          SPECIAL points (lever 5 offers them). The order a character is built in no longer matters.
// State per save: xNVSE's co-save (record NGOC). An old save without it is taken as it stands: nothing is given back.
// NOT here yet (docs/core-rules.md section 14): the level-up screen refusing points above the ceiling, the SPECIAL
// screen showing the world's points, the changed traits, the starter kit.
// Log: Documents\My Games\FalloutNV\ngo_core_rules.log
#include <windows.h>
#include <stdio.h>
#include <string.h>

// ---- settings table: the rules ----
static const int   SKILL_POINTS_PER_LEVEL = 6;
static const int   START_SPECIAL_POINTS   = 3;      // in place of the three tag skills
static const int   SPECIAL_MAX = 10, SKILL_MAX = 100, SKILL_PER_STAT = 10;
static const int   TICKS_BETWEEN_CHECKS   = 20;     // main-loop passes between two rule checks
static const int   ZERO_GUARD_CHECKS      = 30;     // rule checks the start stats are held at 0 after zeroing
static const int   LOG_REPEATS            = 40;     // a repeating line is logged this often at most
static const int   SPECIAL_RETRY_CHECKS   = 150;    // rule checks before the SPECIAL screen comes again after it closed with points unplaced
static const int   ABILITY_LIST_MAX       = 512;    // a longer ability list than this is not walked to its end

// ---- settings table: the game (FalloutNV.exe 1.4.0.525) ----
static const DWORD PLAYER_PTR          = 0x011DEA3C; // PlayerCharacter* (global)
static const DWORD PLAYER_AV_OWNER     = 0xA4;       // PlayerCharacter -> its ActorValueOwner part
static const DWORD AV_INFO_TABLE       = 0x011D61C8; // ActorValueInfo* [77]
static const DWORD AV_INFO_FLAGS       = 0x44;       // ActorValueInfo -> uFlags
static const DWORD AV_FLAG_FLOOR_ONE   = 0x8000, AV_FLAG_SPECIAL = 0x8;
static const int   VT_PERM_INT = 7, VT_LEVEL = 10;   // ActorValueOwner virtuals (GetPermanentActorValue, level)
static const int   VT_PLAYER_MOD_AV    = 0x3A4 / 4;  // PlayerCharacter virtual the book code teaches with
static const DWORD CALL_SKILL_POINT_PERKS = 0x00784F01, FN_PERK_ADJUST = 0x005E58F0;
static const DWORD FN_CHARGEN_CREATE   = 0x007062A0; // (type 0 SPECIAL / 1 tags, points, only add, show tagged)
static const DWORD CHARGEN_CALLS[]     = { 0x005D71BC, 0x005D71D6, 0x005D725C, 0x005D7276,
                                           0x005D72E0, 0x005D7340, 0x005D73B4, 0x005D7420 };
static const DWORD SLOT_SPECIAL_BOOK   = 0x01195568, FN_SPECIAL_BOOK = 0x005CEFE0; // command table: execute slot
static const DWORD SLOT_LOVE_TESTER    = 0x011963C8, FN_LOVE_TESTER  = 0x005CF5E0;
static const DWORD FN_MENU_MODE        = 0x0059C380; // the game's own MenuMode test (0 = any menu)
static const BYTE  START_SCREEN_BYTES[] = { 0x55, 0x8B, 0xEC, 0x51, 0x83 };   // both commands begin like this
static const BYTE  MENU_MODE_BYTES[]   = { 0x55, 0x8B, 0xEC, 0x83, 0xEC, 0x08 };
static const DWORD BOOK_CHECK          = 0x00515131; // call edx (permanent skill); cmp eax, 200; (jge = do not teach)
static const BYTE  BOOK_CHECK_BYTES[]  = { 0xFF, 0xD2, 0x3D, 0xC8, 0x00, 0x00, 0x00 };
static const DWORD FN_DERIVE_SKILL     = 0x00643C90; // AiFormulas::AVDeriveSkill (owner, skill, base only) -> float
static const DWORD DERIVE_SKILL_CALLS[] = { 0x00643BDE, 0x007DFB76, 0x007DFBAA, 0x0093ADAC };   // ALL its callers
static const DWORD CHARGEN_FLOOR       = 0x007545FC; // CharGenMenu::SetDisplayString: push 10; push 1 (shown in 1..10)
static const BYTE  CHARGEN_FLOOR_BYTES[] = { 0x6A, 0x0A, 0x6A, 0x01 };
static const DWORD FN_ACTOR_BASE       = 0x004181E0; // Actor -> its base form (the player's: TESNPC 00000007)
static const BYTE  ACTOR_BASE_BYTES[]  = { 0x55, 0x8B, 0xEC, 0x51, 0x89, 0x4D, 0xFC };
static const DWORD BASE_ABILITY_NODE   = 0x80;       // base form -> first node { item, next } of its ability list
static const DWORD FORM_ID = 0x0C, FORM_FILES = 0x10, FILE_NAME = 0x20;   // form -> id, first file; file -> its name

enum { AV_STRENGTH = 5, AV_PERCEPTION, AV_ENDURANCE, AV_CHARISMA, AV_INTELLIGENCE, AV_AGILITY, AV_LUCK,
       AV_FIRST_SKILL = 32, AV_SKILLS = 14 };
static const char* STAT_NAME[7] = { "Strength", "Perception", "Endurance", "Charisma", "Intelligence", "Agility", "Luck" };
static const char* SKILL_NAME[AV_SKILLS] = { "Barter", "BigGuns", "EnergyWeapons", "Explosives", "Lockpick", "Medicine",
    "MeleeWeapons", "Repair", "Science", "Guns", "Sneak", "Speech", "Survival", "Unarmed" };
static const int   SKILL_STAT[AV_SKILLS] = { AV_CHARISMA, 0 /* Big Guns: not in play */, AV_PERCEPTION, AV_PERCEPTION,
    AV_PERCEPTION, AV_INTELLIGENCE, AV_STRENGTH, AV_INTELLIGENCE, AV_INTELLIGENCE, AV_AGILITY, AV_AGILITY,
    AV_CHARISMA, AV_ENDURANCE, AV_ENDURANCE };

// ---- settings table: the world's SPECIAL points (lever 9). One line per source; tools/core_rules/check_world_sources.py
// reads these lines and checks each against the winning record (the stat, the points, no duration). ----
struct WorldSource { DWORD id; const char* file; int stat; int points; const char* name; };
static const char* FIRST_FILE = "FalloutNV.esm";   // always load index 00: its ids are whole as written here
static const WorldSource WORLD[] = {
    { 0x0630E5, "FalloutNV.esm", AV_STRENGTH, 1, "BobbleStrength" },
    { 0x0630E6, "FalloutNV.esm", AV_PERCEPTION, 1, "BobblePerception" },
    { 0x0630E7, "FalloutNV.esm", AV_ENDURANCE, 1, "BobbleEndurance" },
    { 0x0630E8, "FalloutNV.esm", AV_CHARISMA, 1, "BobbleCharisma" },
    { 0x0630F0, "FalloutNV.esm", AV_INTELLIGENCE, 1, "BobbleIntelligence" },
    { 0x0630F1, "FalloutNV.esm", AV_AGILITY, 1, "BobbleAgility" },
    { 0x0630F2, "FalloutNV.esm", AV_LUCK, 1, "BobbleLuck" },
    { 0x14C129, "FalloutNV.esm", AV_STRENGTH, 1, "ImplantStrengthBoost" },
    { 0x14C12C, "FalloutNV.esm", AV_PERCEPTION, 1, "ImplantPerceptionBoost" },
    { 0x14C12F, "FalloutNV.esm", AV_ENDURANCE, 1, "ImplantEnduranceBoost" },
    { 0x14C131, "FalloutNV.esm", AV_CHARISMA, 1, "ImplantCharismaBoost" },
    { 0x14C133, "FalloutNV.esm", AV_INTELLIGENCE, 1, "ImplantIntelligenceBoost" },
    { 0x14C12B, "FalloutNV.esm", AV_AGILITY, 1, "ImplantAgilityBoost" },
    { 0x14C135, "FalloutNV.esm", AV_LUCK, 1, "ImplantLuckBoost" },
    { 0x0C2526, "FalloutNV.esm", AV_STRENGTH, 1, "MS04StrengthBoost" },
    { 0x0C2527, "FalloutNV.esm", AV_PERCEPTION, 1, "MS04PerceptionBoost" },
    { 0x0098C1, "OldWorldBlues.esm", AV_STRENGTH, 1, "NVDLC03SpinelessStrBoostAE" },
    { 0x014B1F, "OldWorldBlues.esm", AV_STRENGTH, 2, "NVDLC03ReinforcedSpineStrBoostAE" },
};

// ---- xNVSE (PluginAPI.h, only what we call) ----
struct NVSEInterface { UINT32 nvseVersion, runtimeVersion, editorVersion, isEditor;
    void* RegisterCommand; void* SetOpcodeBase; void* (*QueryInterface)(UINT32); UINT32 (*GetPluginHandle)(); };
struct PluginInfo { UINT32 infoVersion; const char* name; UINT32 version; };
struct Message { const char* sender; UINT32 type, dataLen; void* data; };
struct Messaging { UINT32 version; bool (*RegisterListener)(UINT32, const char*, void (*)(Message*)); };
struct ConsoleAPI { UINT32 version; bool (*RunScriptLine)(const char*, void*); };
struct Serialization { UINT32 version;
    void (*SetSaveCallback)(UINT32, void (*)(void*)); void (*SetLoadCallback)(UINT32, void (*)(void*));
    void (*SetNewGameCallback)(UINT32, void (*)(void*));
    bool (*WriteRecord)(UINT32, UINT32, const void*, UINT32); bool (*OpenRecord)(UINT32, UINT32);
    bool (*WriteRecordData)(const void*, UINT32);
    bool (*GetNextRecordInfo)(UINT32*, UINT32*, UINT32*); UINT32 (*ReadRecordData)(void*, UINT32); };
enum { IFACE_SERIALIZATION = 0, IFACE_CONSOLE = 1, IFACE_MESSAGING = 2 };
enum { MSG_EXIT_TO_MENU = 2, MSG_PRELOAD = 6, MSG_POSTLOAD = 8, MSG_NEWGAME = 14, MSG_DEFERRED = 18, MSG_LOOP = 20 };
static const UINT32 RUNTIME_1_4_0_525 = 0x040020D0, RECORD_TYPE = 'NGOC', RECORD_VERSION = 1;

// ---- state (per save) ----
struct State {
    UINT32 known;              // 0 = this save had no record of ours: taken as it stands at the first check
    UINT32 levelSeen;
    UINT32 pendingSpecial;     // SPECIAL points earned, screen not opened yet
    UINT32 startPointsGiven;   // the 3 points in place of the tag skills
    UINT32 specialZeroed;      // the start screens were turned into "all seven to 0"
    INT32  bank[AV_SKILLS];    // skill points held above the ceiling
};
static State g_state;
static int   g_zeroGuard, g_tick, g_inGame;
static int   g_world[7];                 // the world's points per stat, counted at every rule check (lever 9)
static UINT32 g_offered;                 // points the open SPECIAL screen was opened with (lever 5)
static int   g_sumAtOffer, g_retryWait;
static ConsoleAPI* g_console;
static Serialization* g_ser;
static char  g_logPath[MAX_PATH];

typedef void (__cdecl* CharGenCreate_t)(int, int, unsigned char, unsigned char);
typedef bool (__cdecl* MenuMode_t)(void*, void*, void*, double*);
typedef int  (__thiscall* OwnerInt_t)(void*, int);
typedef unsigned short (__thiscall* OwnerLevel_t)(void*);
typedef void (__thiscall* ModAV_t)(void*, int, float, void*);
typedef float (__cdecl* DeriveSkill_t)(void*, int, unsigned char);
typedef void* (__thiscall* ActorBase_t)(void*);
static CharGenCreate_t g_charGen;
static MenuMode_t      g_menuMode;
static DeriveSkill_t   g_deriveSkill;
static ActorBase_t     g_actorBase;

static void Log(const char* fmt, ...)
{
    if (!g_logPath[0]) return;
    FILE* f = nullptr;
    if (fopen_s(&f, g_logPath, "a") || !f) return;
    SYSTEMTIME t; GetLocalTime(&t);
    fprintf(f, "%02d:%02d:%02d ", t.wHour, t.wMinute, t.wSecond);
    va_list a; va_start(a, fmt); vfprintf(f, fmt, a); va_end(a);
    fputc('\n', f); fclose(f);
}
static bool Few(int& counter) { return counter++ < LOG_REPEATS; }

// ---- the player ----
static void* Player() { return *(void**)PLAYER_PTR; }
static void* Owner()  { void* p = Player(); return p ? (char*)p + PLAYER_AV_OWNER : nullptr; }
static int PermInt(int av) { void* o = Owner(); return ((OwnerInt_t)(*(void***)o)[VT_PERM_INT])(o, av); }
static int Level()         { void* o = Owner(); return ((OwnerLevel_t)(*(void***)o)[VT_LEVEL])(o); }
static void ModSkill(int av, int by) { void* p = Player(); ((ModAV_t)(*(void***)p)[VT_PLAYER_MOD_AV])(p, av, (float)by, nullptr); }
static bool AnyMenu() { double r = 0; if (!g_menuMode) return true; g_menuMode(nullptr, nullptr, nullptr, &r); return r != 0; }
static void Say(const char* line) { if (g_console) g_console->RunScriptLine(line, nullptr); }
static int Clamp(int v, int lo, int hi) { return v < lo ? lo : v > hi ? hi : v; }

static int Ceiling(int skill)   // skill = 0..13
{
    int stat = SKILL_STAT[skill];
    if (!stat) return SKILL_MAX;
    return Clamp(PermInt(stat) + g_world[stat - AV_STRENGTH], 0, SPECIAL_MAX) * SKILL_PER_STAT;
}
static int SpecialSum() { int sum = 0; for (int av = AV_STRENGTH; av <= AV_LUCK; av++) sum += PermInt(av); return sum; }
static int RoomForSpecial()     // points that can still be placed: the player's own + the world's points fill a stat
{
    int room = 0;
    for (int i = 0; i < 7; i++) { int free = SPECIAL_MAX - PermInt(AV_STRENGTH + i) - g_world[i]; if (free > 0) room += free; }
    return room;
}

// ---- patch helpers ----
static bool Same(DWORD at, const BYTE* expect, int n, const char* what)
{
    if (!memcmp((void*)at, expect, n)) return true;
    Log("%s: the bytes at 0x%08X are not the game's own (another add-on?): LEFT ALONE, this rule is OFF", what, at);
    return false;
}
static bool Write(DWORD at, const void* bytes, int n)
{
    DWORD old;
    if (!VirtualProtect((void*)at, n, PAGE_EXECUTE_READWRITE, &old)) return false;
    memcpy((void*)at, bytes, n);
    VirtualProtect((void*)at, n, old, &old);
    FlushInstructionCache(GetCurrentProcess(), (void*)at, n);
    return true;
}
static DWORD RepointCall(DWORD site, DWORD expect, void* to, const char* what)   // -> the old target, 0 = left alone
{
    BYTE* p = (BYTE*)site;
    DWORD target = p[0] == 0xE8 ? site + 5 + *(LONG*)(p + 1) : 0;
    if (target != expect) { Log("%s: 0x%08X does not CALL 0x%08X (it is 0x%08X): LEFT ALONE, this rule is OFF", what, site, expect, target); return 0; }
    LONG rel = (LONG)((DWORD)to - (site + 5));
    if (!Write(site + 1, &rel, 4)) { Log("%s: could not write at 0x%08X", what, site); return 0; }
    return target;
}

// A command is taken at its own first bytes, not in the game's command table: xNVSE runs every command from its own
// copy of that table, so a slot changed in the game's table is never used (seen live 2026-12-22: the baby book opened).
// The command is never run again, so a plain jump is enough; nothing of it has to be kept.
static bool EntryJump(DWORD fn, void* to, const char* what)
{
    if (!Same(fn, START_SCREEN_BYTES, sizeof(START_SCREEN_BYTES), what)) return false;
    BYTE jump[5] = { 0xE9 };
    LONG rel = (LONG)((DWORD)to - (fn + 5));
    memcpy(jump + 1, &rel, 4);
    bool ok = Write(fn, jump, 5);
    Log("%s: the command at 0x%08X %s", what, fn, ok ? "is ours now" : "could not be written");
    return ok;
}

// ---- LEVER 1 ----
static void SpecialFloorZero()
{
    void** table = (void**)AV_INFO_TABLE;
    for (int av = AV_STRENGTH; av <= AV_LUCK; av++) {
        char* info = (char*)table[av];
        if (!info) { Log("lever 1: no info object for %s: floor NOT changed", STAT_NAME[av - AV_STRENGTH]); continue; }
        DWORD* flags = (DWORD*)(info + AV_INFO_FLAGS), before = *flags;
        if (!(before & AV_FLAG_SPECIAL)) { Log("lever 1: %s flags 0x%X do not look like a SPECIAL stat: LEFT ALONE", STAT_NAME[av - AV_STRENGTH], before); continue; }
        *flags = before & ~AV_FLAG_FLOOR_ONE;
        Log("lever 1: %s flags 0x%X -> 0x%X (floor %d -> 0)", STAT_NAME[av - AV_STRENGTH], before, *flags, before & AV_FLAG_FLOOR_ONE ? 1 : 0);
    }
}

static void ScreenFloorZero()   // the SPECIAL point screen shows a stat through a floor of its own: 1 -> 0
{
    if (!Same(CHARGEN_FLOOR, CHARGEN_FLOOR_BYTES, sizeof(CHARGEN_FLOOR_BYTES), "lever 1 (the SPECIAL screen's shown floor)")) return;
    BYTE zero = 0;
    bool ok = Write(CHARGEN_FLOOR + 3, &zero, 1);
    Log("lever 1: the SPECIAL screen's shown floor 1 -> %d%s", *(BYTE*)(CHARGEN_FLOOR + 3), ok ? "" : "  (could not be written)");
}

// ---- LEVER 2 ----
static void __cdecl SkillPointsStep(int, void*, float* value)
{
    static int n;
    float before = *value;
    *value = (float)SKILL_POINTS_PER_LEVEL;
    if (Few(n)) Log("lever 2: skill points this level-up: the game's sum %.0f -> %.0f", before, *value);
}

// ---- LEVER 3 ----
static void __cdecl CharGenGate(int type, int points, unsigned char onlyAdd, unsigned char showTagged)
{
    static int n;
    if (type == 1 && !onlyAdd) {
        if (g_state.startPointsGiven) { if (Few(n)) Log("lever 3: tag screen asked again (%d): nothing, the start points were given", points); return; }
        g_state.startPointsGiven = 1;
        g_state.pendingSpecial += START_SPECIAL_POINTS;
        Log("lever 3: tag screen (%d skills) -> %d SPECIAL points wait instead", points, START_SPECIAL_POINTS);
        return;
    }
    if (type == 1) { if (Few(n)) Log("lever 3: extra tag skill (%d) asked: nothing, there are no tag skills", points); return; }
    if (!onlyAdd) { if (Few(n)) Log("lever 3: 'set SPECIAL from scratch' screen (%d points) asked: not opened", points); return; }
    if (Few(n)) Log("lever 3: add %d SPECIAL point(s): passed on", points);
    g_charGen(type, points, onlyAdd, showTagged);
}

// ---- LEVER 4 ----
static void ZeroSpecial(const char* why)
{
    if (!Owner()) return;
    char line[64], before[64] = "", *b = before;
    for (int i = 0; i < 7; i++) b += sprintf_s(b, before + sizeof(before) - b, "%d ", PermInt(AV_STRENGTH + i));
    for (int i = 0; i < 7; i++) { sprintf_s(line, "player.SetAV %s 0", STAT_NAME[i]); Say(line); }
    char after[64] = ""; b = after;
    for (int i = 0; i < 7; i++) b += sprintf_s(b, after + sizeof(after) - b, "%d ", PermInt(AV_STRENGTH + i));
    Log("lever 4: SPECIAL set to 0 (%s): %s-> %s", why, before, after);
}
static bool __cdecl StartScreenGate(void*, void*, void*, void*, void*, void*, double*, UINT32*)
{
    static int n;
    if (g_state.specialZeroed) { if (Few(n)) Log("lever 4: a SPECIAL start screen asked again: nothing"); return true; }
    g_state.specialZeroed = 1;
    g_zeroGuard = ZERO_GUARD_CHECKS;
    ZeroSpecial("the start screen was asked for");
    return true;
}

// ---- LEVER 8 ----
// Step 1 of the player's skill (the sum from SPECIAL); steps 2 and 3 (own points, boosts) are added by the callers.
// May be asked from other threads than the main one (other actors' AI reads skills): only reads, and a log line.
static float __cdecl DeriveSkillGate(void* owner, int av, unsigned char baseOnly)
{
    static int seen[AV_SKILLS], others;
    float game = g_deriveSkill(owner, av, baseOnly);
    void* player = *(void**)PLAYER_PTR;
    if (!owner || !player || owner != (char*)player + PLAYER_AV_OWNER) {
        if (game != 0 && Few(others)) Log("lever 8: someone else's actor value %d: the game's own sum %.0f, passed on untouched", av, game);
        return game;
    }
    int s = av - AV_FIRST_SKILL;
    if (s >= 0 && s < AV_SKILLS && !seen[s]) { seen[s] = 1; Log("lever 8: the player's %s: the game's own sum %.0f -> 0", SKILL_NAME[s], game); }
    return 0.0f;
}

// ---- LEVER 9 ----
static void CountWorld()        // which of the world's sources the player has: read off the base form's ability list
{
    void* p = Player();
    char* base = p && g_actorBase ? (char*)g_actorBase(p) : nullptr;
    if (!base) return;
    int now[7] = { 0 }, items = 0;
    char has[256] = "";
    for (void** node = (void**)(base + BASE_ABILITY_NODE); node && items < ABILITY_LIST_MAX; node = (void**)node[1], items++) {
        char* ability = (char*)node[0];
        if (!ability) continue;
        DWORD id = *(DWORD*)(ability + FORM_ID);
        for (const WorldSource& w : WORLD) {
            if ((id & 0xFFFFFF) != w.id) continue;
            bool first = !_stricmp(w.file, FIRST_FILE);
            if (first != ((id >> 24) == 0)) continue;
            if (!first) {                                   // any other file: its load index varies, so go by its name
                char* file = *(char**)(ability + FORM_FILES);
                if (!file || _strnicmp(file + FILE_NAME, w.file, strlen(w.file) + 1)) continue;
            }
            now[w.stat - AV_STRENGTH] += w.points;
            if (strlen(has) + strlen(w.name) + 2 < sizeof(has)) { strcat_s(has, w.name); strcat_s(has, " "); }
        }
    }
    if (!memcmp(now, g_world, sizeof(now))) return;
    Log("lever 9: the world's points: %d %d %d %d %d %d %d -> %d %d %d %d %d %d %d (%d abilities read; has: %s)",
        g_world[0], g_world[1], g_world[2], g_world[3], g_world[4], g_world[5], g_world[6],
        now[0], now[1], now[2], now[3], now[4], now[5], now[6], items, has[0] ? has : "none ");
    memcpy(g_world, now, sizeof(now));
}
static void WorldOverflow()     // own points + world points over 10: the surplus comes off the own points and waits as free points
{
    static int n;
    for (int i = 0; i < 7; i++) {
        int av = AV_STRENGTH + i, own = PermInt(av), over = own + g_world[i] - SPECIAL_MAX;
        if (over <= 0 || own <= 0) continue;
        int take = min(over, own);
        char line[160];
        sprintf_s(line, "player.SetAV %s %d", STAT_NAME[i], own - take); Say(line);
        int after = PermInt(av);
        bool landed = after == own - take;
        if (landed) g_state.pendingSpecial += take;
        if (Few(n)) Log("lever 9: %s own %d + world %d = %d: own -> %d, %d free point(s) wait now%s", STAT_NAME[i], own, g_world[i],
                        own + g_world[i], after, g_state.pendingSpecial, landed ? "" : "  !! the stat did not move as asked: nothing counted");
        if (landed) { sprintf_s(line, "MessageEx \"%s is full. %d point(s) are yours to place elsewhere.\"", STAT_NAME[i], take); Say(line); }
    }
}

// ---- LEVER 7 ----
static int __fastcall BookGate(void* owner, void*, int av)   // -1 = teach, 0 = the game's own "do not teach" path
{
    int have = ((OwnerInt_t)(*(void***)owner)[VT_PERM_INT])(owner, av);
    int skill = av - AV_FIRST_SKILL;
    int top = skill >= 0 && skill < AV_SKILLS ? Ceiling(skill) : SKILL_MAX;
    if (top > SKILL_MAX) top = SKILL_MAX;
    bool teach = have < top;
    Log("lever 7: book for actor value %d: skill %d, ceiling %d -> %s", av, have, top, teach ? "taught" : "waits unused");
    if (!teach) Say(top >= SKILL_MAX ? "MessageEx \"You know all there is to know about this.\""
                                     : "MessageEx \"You cannot take this in yet. The book waits.\"");
    return teach ? -1 : 0;
}

// ---- LEVERS 5 and 6, and the start guard: the main loop ----
static void RuleCheck()
{
    static int n;
    if (!g_state.known) {      // an old save, or a start before our first save: take it as it stands
        g_state.known = 1; g_state.levelSeen = Level(); g_state.startPointsGiven = 1; g_state.specialZeroed = 1;
        Log("state: this save has no record of ours: taken as it stands at level %u, nothing given back", g_state.levelSeen);
    }
    if (g_zeroGuard > 0) {     // lever 4: hold the start stats at 0 while the start script may still write
        g_zeroGuard--;
        int sum = 0; for (int av = AV_STRENGTH; av <= AV_LUCK; av++) sum += PermInt(av);
        if (sum) ZeroSpecial("something wrote them after the start screen");
    }
    UINT32 level = (UINT32)Level();
    if (level > g_state.levelSeen) {
        g_state.pendingSpecial += level - g_state.levelSeen;
        Log("lever 5: level %u -> %u: %u SPECIAL point(s) wait", g_state.levelSeen, level, g_state.pendingSpecial);
        g_state.levelSeen = level;
    }
    CountWorld();              // lever 9: also with a menu open (a book read from the Pip-Boy asks for its ceiling)
    if (AnyMenu()) return;     // everything below waits until no menu is open (the level-up screen has closed)
    if (g_offered) {           // lever 5: the SPECIAL screen has closed: only what the stats rose by counts as given
        int sum = SpecialSum(), rose = Clamp(sum - g_sumAtOffer, 0, (int)min(g_offered, g_state.pendingSpecial));
        g_state.pendingSpecial -= rose;
        Log("lever 5: the SPECIAL screen closed: %d of %u point(s) placed (the seven together %d -> %d), %u still wait",
            rose, g_offered, g_sumAtOffer, sum, g_state.pendingSpecial);
        if ((UINT32)rose < g_offered) g_retryWait = SPECIAL_RETRY_CHECKS;
        g_offered = 0;
    }
    WorldOverflow();           // lever 9: after the screen is counted, before points are offered again
    if (g_retryWait > 0) g_retryWait--;
    if (g_state.pendingSpecial && !g_zeroGuard && !g_retryWait && g_charGen) {
        int room = RoomForSpecial();
        if (!room) {
            Log("lever 5: %u point(s) not offered: all seven stats are full (own + world = %d)", g_state.pendingSpecial, SPECIAL_MAX);
            g_state.pendingSpecial = 0;
        } else {
            g_offered = min(g_state.pendingSpecial, (UINT32)room); g_sumAtOffer = SpecialSum();
            Log("lever 5: opening the SPECIAL screen with %u point(s) (%u wait, room for %d)", g_offered, g_state.pendingSpecial, room);
            g_charGen(0, (int)g_offered, 1, 1);
            return;
        }
    }
    for (int s = 0; s < AV_SKILLS; s++) {
        if (!SKILL_STAT[s]) continue;
        int av = AV_FIRST_SKILL + s, have = PermInt(av), top = Ceiling(s), move = 0;
        if (have > top) move = top - have;                                        // down into the bank
        else if (have < top && g_state.bank[s] > 0) move = min(g_state.bank[s], top - have);   // back out of it
        if (!move) continue;
        ModSkill(av, move);
        g_state.bank[s] -= move;
        int after = PermInt(av);
        if (Few(n)) Log("lever 6: %s %d, ceiling %d: moved %+d -> %d, bank %d%s", SKILL_NAME[s], have, top, move, after,
                        g_state.bank[s], after == have + move ? "" : "  !! the skill did not move as asked");
        if (after != have + move) { g_state.bank[s] += move; continue; }            // not ours to count if it did not land
        if (move < 0) { char line[160]; sprintf_s(line, "MessageEx \"%s is held at %d by its SPECIAL stat. %d point(s) wait.\"", SKILL_NAME[s], top, g_state.bank[s]); Say(line); }
    }
}

// ---- co-save ----
static void OnSave(void*) { if (g_ser) g_ser->WriteRecord(RECORD_TYPE, RECORD_VERSION, &g_state, sizeof(g_state)); }
static void OnNewGame(void*)
{
    memset(&g_state, 0, sizeof(g_state)); g_state.known = 1; g_state.levelSeen = 1; g_zeroGuard = 0;
    g_offered = 0; g_retryWait = 0; memset(g_world, 0, sizeof(g_world));
    Log("state: new game: level 1, nothing given yet");
}
static void OnLoad(void*)
{
    memset(&g_state, 0, sizeof(g_state)); g_zeroGuard = 0;
    g_offered = 0; g_retryWait = 0; memset(g_world, 0, sizeof(g_world));
    UINT32 type, version, length;
    while (g_ser && g_ser->GetNextRecordInfo(&type, &version, &length)) {
        if (type != RECORD_TYPE || version != RECORD_VERSION || length != sizeof(g_state)) continue;
        g_ser->ReadRecordData(&g_state, sizeof(g_state));
        Log("state: loaded: level seen %u, %u point(s) waiting, start points %u, zeroed %u", g_state.levelSeen,
            g_state.pendingSpecial, g_state.startPointsGiven, g_state.specialZeroed);
    }
}

static void OnMessage(Message* m)
{
    switch (m->type) {
    case MSG_DEFERRED: SpecialFloorZero(); ScreenFloorZero(); break;
    case MSG_PRELOAD: case MSG_EXIT_TO_MENU: g_inGame = 0; break;
    case MSG_POSTLOAD: g_inGame = m->data != nullptr; break;
    case MSG_NEWGAME: g_inGame = 1; break;
    case MSG_LOOP:
        if (g_inGame && Player() && ++g_tick >= TICKS_BETWEEN_CHECKS) { g_tick = 0; RuleCheck(); }
        break;
    }
}

extern "C" __declspec(dllexport) bool NVSEPlugin_Query(const NVSEInterface* nvse, PluginInfo* info)
{
    info->infoVersion = 1; info->name = "NeverGetsOldCoreRules"; info->version = 1;
    return !nvse->isEditor && nvse->runtimeVersion == RUNTIME_1_4_0_525;
}

extern "C" __declspec(dllexport) bool NVSEPlugin_Load(const NVSEInterface* nvse)
{
    if (nvse->isEditor) return true;
    char home[MAX_PATH];
    if (GetEnvironmentVariableA("USERPROFILE", home, MAX_PATH))
        sprintf_s(g_logPath, "%s/Documents/My Games/FalloutNV/ngo_core_rules.log", home);
    Log("NeverGetsOldCoreRules 1 loading");
    UINT32 me = nvse->GetPluginHandle();
    g_console = (ConsoleAPI*)nvse->QueryInterface(IFACE_CONSOLE);
    g_ser = (Serialization*)nvse->QueryInterface(IFACE_SERIALIZATION);
    Messaging* msg = (Messaging*)nvse->QueryInterface(IFACE_MESSAGING);
    if (!g_console || !g_ser || !msg) { Log("xNVSE did not hand over console / co-save / messages: nothing is on"); return true; }
    g_ser->SetSaveCallback(me, OnSave); g_ser->SetLoadCallback(me, OnLoad); g_ser->SetNewGameCallback(me, OnNewGame);
    msg->RegisterListener(me, "NVSE", OnMessage);

    if (Same(FN_MENU_MODE, MENU_MODE_BYTES, sizeof(MENU_MODE_BYTES), "menu test")) g_menuMode = (MenuMode_t)FN_MENU_MODE;

    if (RepointCall(CALL_SKILL_POINT_PERKS, FN_PERK_ADJUST, (void*)&SkillPointsStep, "lever 2"))
        Log("lever 2: on (skill points per level-up = %d)", SKILL_POINTS_PER_LEVEL);

    int gates = 0;
    for (DWORD site : CHARGEN_CALLS) if (RepointCall(site, FN_CHARGEN_CREATE, (void*)&CharGenGate, "lever 3")) gates++;
    if (gates) g_charGen = (CharGenCreate_t)FN_CHARGEN_CREATE;
    Log("lever 3: %d of %d screen calls go through us", gates, (int)(sizeof(CHARGEN_CALLS) / sizeof(DWORD)));

    EntryJump(FN_SPECIAL_BOOK, (void*)&StartScreenGate, "lever 4 (baby book)");
    EntryJump(FN_LOVE_TESTER, (void*)&StartScreenGate, "lever 4 (Vigor Tester)");

    int sums = 0;
    g_deriveSkill = (DeriveSkill_t)FN_DERIVE_SKILL;         // before the first call can come through the gate
    for (DWORD site : DERIVE_SKILL_CALLS) if (RepointCall(site, FN_DERIVE_SKILL, (void*)&DeriveSkillGate, "lever 8")) sums++;
    Log("lever 8: %d of %d calls of the skill sum go through us (the player's skills start at 0)%s", sums,
        (int)(sizeof(DERIVE_SKILL_CALLS) / sizeof(DWORD)), sums == (int)(sizeof(DERIVE_SKILL_CALLS) / sizeof(DWORD)) ? "" : "  !! NOT all: this rule is only partly on");

    if (Same(FN_ACTOR_BASE, ACTOR_BASE_BYTES, sizeof(ACTOR_BASE_BYTES), "lever 9")) {
        g_actorBase = (ActorBase_t)FN_ACTOR_BASE;
        Log("lever 9: on (%d world sources known; a world point for a full stat becomes a free point)", (int)(sizeof(WORLD) / sizeof(WORLD[0])));
    }

    if (Same(BOOK_CHECK, BOOK_CHECK_BYTES, sizeof(BOOK_CHECK_BYTES), "lever 7")) {
        BYTE patch[7] = { 0xE8, 0, 0, 0, 0, 0x85, 0xC0 };                 // call BookGate; test eax, eax  (jge follows)
        *(LONG*)(patch + 1) = (LONG)((DWORD)&BookGate - (BOOK_CHECK + 5));
        Log("lever 7: %s", Write(BOOK_CHECK, patch, 7) ? "on (a book at a full skill waits unused)" : "could not be written");
    }
    return true;
}
