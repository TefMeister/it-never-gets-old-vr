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
// LEVER 6  Skill ceiling 10 x governing stat (and never over 100).  Main loop, after every writer (level-up screen,
//          quests, bobbleheads, the console): what stands above the ceiling is moved to a bank for that skill and
//          comes back by itself when the stat rises. Nothing is lost, nothing can pass the ceiling.
// LEVER 7  A book at a full skill waits unused.  The game's own check before teaching ("skill under 200", 0x00515131)
//          becomes ours ("skill under its ceiling"): at the ceiling the game takes its own "do not teach" path.
// State per save: xNVSE's co-save (record NGOC). An old save without it is taken as it stands: nothing is given back.
// NOT here yet (docs/core-rules.md section 11): the world-point overflow FO-036, the changed traits, the starter kit.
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

enum { AV_STRENGTH = 5, AV_PERCEPTION, AV_ENDURANCE, AV_CHARISMA, AV_INTELLIGENCE, AV_AGILITY, AV_LUCK,
       AV_FIRST_SKILL = 32, AV_SKILLS = 14 };
static const char* STAT_NAME[7] = { "Strength", "Perception", "Endurance", "Charisma", "Intelligence", "Agility", "Luck" };
static const char* SKILL_NAME[AV_SKILLS] = { "Barter", "BigGuns", "EnergyWeapons", "Explosives", "Lockpick", "Medicine",
    "MeleeWeapons", "Repair", "Science", "Guns", "Sneak", "Speech", "Survival", "Unarmed" };
static const int   SKILL_STAT[AV_SKILLS] = { AV_CHARISMA, 0 /* Big Guns: not in play */, AV_PERCEPTION, AV_PERCEPTION,
    AV_PERCEPTION, AV_INTELLIGENCE, AV_STRENGTH, AV_INTELLIGENCE, AV_INTELLIGENCE, AV_AGILITY, AV_AGILITY,
    AV_CHARISMA, AV_ENDURANCE, AV_ENDURANCE };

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
static ConsoleAPI* g_console;
static Serialization* g_ser;
static char  g_logPath[MAX_PATH];

typedef void (__cdecl* CharGenCreate_t)(int, int, unsigned char, unsigned char);
typedef bool (__cdecl* MenuMode_t)(void*, void*, void*, double*);
typedef int  (__thiscall* OwnerInt_t)(void*, int);
typedef unsigned short (__thiscall* OwnerLevel_t)(void*);
typedef void (__thiscall* ModAV_t)(void*, int, float, void*);
static CharGenCreate_t g_charGen;
static MenuMode_t      g_menuMode;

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
    return Clamp(PermInt(stat), 0, SPECIAL_MAX) * SKILL_PER_STAT;
}
static bool RoomForSpecial()
{
    for (int av = AV_STRENGTH; av <= AV_LUCK; av++) if (PermInt(av) < SPECIAL_MAX) return true;
    return false;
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
    if (AnyMenu()) return;     // everything below waits until no menu is open (the level-up screen has closed)
    if (g_state.pendingSpecial && !g_zeroGuard) {
        UINT32 give = g_state.pendingSpecial; g_state.pendingSpecial = 0;
        if (!RoomForSpecial()) Log("lever 5: %u point(s) not offered: all seven stats are at %d", give, SPECIAL_MAX);
        else if (g_charGen)   { Log("lever 5: opening the SPECIAL screen with %u point(s)", give); g_charGen(0, (int)give, 1, 1); return; }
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
    Log("state: new game: level 1, nothing given yet");
}
static void OnLoad(void*)
{
    memset(&g_state, 0, sizeof(g_state)); g_zeroGuard = 0;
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
    case MSG_DEFERRED: SpecialFloorZero(); break;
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

    if (Same(BOOK_CHECK, BOOK_CHECK_BYTES, sizeof(BOOK_CHECK_BYTES), "lever 7")) {
        BYTE patch[7] = { 0xE8, 0, 0, 0, 0, 0x85, 0xC0 };                 // call BookGate; test eax, eax  (jge follows)
        *(LONG*)(patch + 1) = (LONG)((DWORD)&BookGate - (BOOK_CHECK + 5));
        Log("lever 7: %s", Write(BOOK_CHECK, patch, 7) ? "on (a book at a full skill waits unused)" : "could not be written");
    }
    return true;
}
