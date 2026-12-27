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
// LEVER 10 The level-up screen refuses skill points above the ceiling (below the level cap).  Three steps, in the
//          screen's own order: (a) when the screen is made, the points it hands out are cut to the room left under all
//          the ceilings, at the step that already writes the 6 (lever 2); what does not fit is CARRIED to the next
//          level-up (the screen will not close with points unspent, so they cannot stay on it); (b) when a skill's
//          row is filled in, its own "highest value" field (100 in the layout file) gets the ceiling, so the game's
//          own layout hides the + arrow there; (c) the + arrow's click asks us last: at the ceiling it counts as not
//          shown. At the level cap none of this runs: there is no later screen for carried points, so points go
//          above the ceiling as before and lever 6 banks them.
// LEVER 11 The SPECIAL point screen shows own + world points.  Each row has an "extra value" field the game reads
//          (shown number = own + extra + added; the + arrow shows while that is under 10) and never writes. We fill
//          it with the world's points when the row is made, just before the game draws the number. What the screen
//          WRITES stays the player's own points. Lever 9's overflow stays as the net under it.
// LEVER 12 The implant clinic sells an implant for a stat that is 10 from the player's own points.  Its 14 dialogue
//          lines ask "own points == 10" (the refusal) or "own points < 10" (the offer). Once, after the game's data
//          is loaded and before any dialogue runs, the 10 in those conditions becomes 11 in memory (data, no code):
//          the refusal can never be true, the offer always is. The implant's point then meets lever 9, which frees
//          one of the player's own points. Whatever plugin wins those lines, the change is made on the loaded line.
// Log: Documents\My Games\FalloutNV\ngo_core_rules.log
// LEVER 13 Armor is extra health (FO-031): its own file, ngo_armor_pool.cpp.
// LEVERS 14 and 15 Armor conditions, creatures and robots (FO-046, FO-048): ngo_toughness.cpp.
// LEVERS 16 to 18 The level-up screen can always be left, perk picks wait, Educated (FO-029, FO-050, FO-040): ngo_perk_page.cpp.
// LEVER 19 The starter kit (FO-035): ngo_starter_kit.cpp.   LEVER 20 Chems and drinks (FO-031): ngo_chems.cpp.
#include <windows.h>
#include <stdio.h>
#include <string.h>
#include "ngo_shared.h"

// ---- settings table: the rules ----
static const int   SKILL_POINTS_PER_LEVEL = 6;
static const int   START_SPECIAL_POINTS   = 3;      // in place of the three tag skills
static const int   SPECIAL_MAX = 10, SKILL_MAX = 100, SKILL_PER_STAT = 10;
static const int   TICKS_BETWEEN_CHECKS   = 20;     // main-loop passes between two rule checks
static const int   ZERO_GUARD_CHECKS      = 30;     // rule checks the start stats are held at 0 after zeroing
static const int   LOG_REPEATS            = 40;     // a repeating line is logged this often at most
static const int   SPECIAL_RETRY_CHECKS   = 150;    // rule checks before the SPECIAL screen comes again after it closed with points unplaced
static const int   ABILITY_LIST_MAX       = 512;    // a longer ability list than this is not walked to its end
static const int   LEVEL_CAP              = 50;     // the plugin's level cap: at it, lever 10 is off (no later screen)

// ---- settings table: the game (FalloutNV.exe 1.4.0.525) ----
static const DWORD PLAYER_PTR          = 0x011DEA3C; // PlayerCharacter* (global)
static const DWORD PLAYER_AV_OWNER     = 0xA4;       // PlayerCharacter -> its ActorValueOwner part
static const DWORD AV_INFO_TABLE       = 0x011D61C8; // ActorValueInfo* [77]
static const DWORD AV_INFO_FLAGS       = 0x44;       // ActorValueInfo -> uFlags
static const DWORD AV_FLAG_FLOOR_ONE   = 0x8000, AV_FLAG_SPECIAL = 0x8;
static const int   VT_BASE_INT = 0;                 // ActorValueOwner virtual GetBaseActorValue: the points the player placed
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

static const DWORD LEVELUP_MENU_PTR    = 0x011D9FDC; // LevelUpMenu* (global), LEVELUP_SKILL_LIST = its list of skill rows
static const DWORD LEVELUP_SKILL_LIST  = 0x64, CHARGEN_ATTR_LIST = 0x58;   // CharGenMenu -> its list of rows
static const DWORD CALL_ARROW_SHOWN    = 0x00785BA2, FN_TILE_NONZERO = 0x00A01230; // LevelUpMenu::DoClick: "is the arrow shown"
static const DWORD CALL_SKILL_ROW_BASE = 0x00785653, FN_TILE_SET_INT = 0x00700320; // LevelUpMenu::InitLists: row's base value
static const DWORD CALL_ATTR_ROW_SHOWN = 0x00753AE2, FN_CHARGEN_SHOW = 0x007545A0; // CharGenMenu::InitAttributeList: draw the number
static const DWORD FN_LIST_ITEM        = 0x007E1110; // list (row) -> the actor value the row stands for
static const DWORD FN_TILE_GET         = 0x00A011B0, FN_TILE_SET_FLOAT = 0x00A012D0, FN_TRAIT_ID = 0x00A00940;
static const BYTE  LIST_ITEM_BYTES[]   = { 0x55, 0x8B, 0xEC, 0x83, 0xEC, 0x0C, 0x89, 0x4D };
static const BYTE  TILE_GET_BYTES[]    = { 0x55, 0x8B, 0xEC, 0x83, 0xEC, 0x0C, 0x89, 0x4D };
static const BYTE  TILE_SET_FLOAT_BYTES[] = { 0x55, 0x8B, 0xEC, 0x6A, 0xFF, 0x68, 0x62, 0xCD };
static const BYTE  TRAIT_ID_BYTES[]    = { 0x55, 0x8B, 0xEC, 0x6A, 0xFF, 0x68, 0x94, 0xCC };
static const DWORD CHARGEN_EXTRA_TRAIT = 0x011D9214; // holds the number of the rows' "_ExtraValue" field
static const DWORD TILE_PARENT         = 0x28;       // a screen part -> the part it sits in
static const DWORD TRAIT_VISIBLE       = 0xFA3, TRAIT_ID = 0xFAA;
static const int   ARROW_UP            = 14;         // the level-up screen's + arrow (13 is the - arrow)
static const DWORD FN_FORM_BY_ID       = 0x004839C0; // TESForm::GetFormByNumericID
static const BYTE  FORM_BY_ID_BYTES[]  = { 0x55, 0x8B, 0xEC, 0x51, 0xC7, 0x45, 0xFC, 0x00 };
static const DWORD INFO_CONDITION_NODE = 0x18;       // dialogue line -> first node { condition, next } of its list
static const DWORD COND_FLAGS = 0x00, COND_VALUE = 0x04, COND_FUNCTION = 0x08, COND_PARAM = 0x0C;
static const DWORD COND_FLAG_GLOBAL = 0x4, COND_FN_BASE_AV = 277, COND_FN_MASK = 0xFFF;   // GetBaseActorValue
static const int   CONDITION_LIST_MAX  = 64;
// The clinic's lines (FalloutNV.esm): per stat the "already 10" refusal and the offer. tools/core_rules/check_clinic.py
// reads this list and checks each against the winning record.
static const DWORD CLINIC_LINES[]      = { 0x14C50B, 0x14B0B9,    // Strength
                                           0x14C507, 0x14B0B5,    // Perception
                                           0x14CCB2, 0x14B0BA,    // Endurance
                                           0x14CCD2, 0x14CCD3,    // Charisma
                                           0x14CCC5, 0x14B0BB,    // Intelligence
                                           0x14CCBA, 0x14B0B7,    // Agility
                                           0x14CCC1, 0x14CCC2 };  // Luck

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
    void* RegisterCommand; void (*SetOpcodeBase)(UINT32); void* (*QueryInterface)(UINT32); UINT32 (*GetPluginHandle)(); };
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
static const UINT32 RUNTIME_1_4_0_525 = 0x040020D0, RECORD_TYPE = 'NGOC', RECORD_VERSION = 3;
// xNVSE saves the record only of an add-on with a number of its own; checked against the installed ones by tools/core_rules/check_save_record.py
static const UINT32 OUR_NUMBER = 0x3F20;

// ---- state (per save) ----
struct State {
    UINT32 known;              // 0 = this save had no record of ours: taken as it stands at the first check
    UINT32 levelSeen;
    UINT32 pendingSpecial;     // SPECIAL points earned, screen not opened yet
    UINT32 startPointsGiven;   // the 3 points in place of the tag skills
    UINT32 specialZeroed;      // the start screens were turned into "all seven to 0"
    INT32  bank[AV_SKILLS];    // skill points held above the ceiling
    UINT32 carrySkill;         // level-up skill points that found no room under the ceilings (record version 2)
    MoreState more;            // Educated's points, waiting perk picks, the starter kit (record version 3)
};
static const UINT32 STATE_SIZE_V1 = offsetof(State, carrySkill), STATE_SIZE_V2 = offsetof(State, more);
static_assert(STATE_SIZE_V1 == 76 && STATE_SIZE_V2 == 80 && sizeof(State) == 92, "an older save's record would no longer be read");
static State g_state;
MoreState& More() { return g_state.more; }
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
typedef unsigned char (__thiscall* TileNonZero_t)(void*, DWORD);
typedef void  (__thiscall* TileSetInt_t)(void*, DWORD, int);
typedef void  (__thiscall* TileSetFloat_t)(void*, DWORD, float, unsigned char);
typedef float (__thiscall* TileGet_t)(void*, DWORD);
typedef int   (__thiscall* ListItem_t)(void*, void*);
typedef DWORD (__cdecl* TraitId_t)(const char*, int);
typedef void  (__thiscall* CharGenShow_t)(void*, void*);
static TileNonZero_t   g_tileNonZero;
static TileSetInt_t    g_tileSetInt;
static TileSetFloat_t  g_tileSetFloat;
static TileGet_t       g_tileGet;
static ListItem_t      g_listItem;
static TraitId_t       g_traitId;
static CharGenShow_t   g_charGenShow;
typedef void* (__cdecl* FormById_t)(DWORD);
static CharGenCreate_t g_charGen;
static MenuMode_t      g_menuMode;
static DeriveSkill_t   g_deriveSkill;
static ActorBase_t     g_actorBase;

void Log(const char* fmt, ...)
{
    if (!g_logPath[0]) return;
    FILE* f = nullptr;
    if (fopen_s(&f, g_logPath, "a") || !f) return;
    SYSTEMTIME t; GetLocalTime(&t);
    fprintf(f, "%02d:%02d:%02d ", t.wHour, t.wMinute, t.wSecond);
    va_list a; va_start(a, fmt); vfprintf(f, fmt, a); va_end(a);
    fputc('\n', f); fclose(f);
}
void* FormById(DWORD id)        // the answer is checked: a form whose own id is the id asked for
{
    char* form = (char*)((FormById_t)FN_FORM_BY_ID)(id);
    return form && *(DWORD*)(form + FORM_ID) == id ? form : nullptr;
}
bool FromFile(void* form, const char* name)
{
    char* file = *(char**)((char*)form + FORM_FILES);
    return file && !_strnicmp(file + FILE_NAME, name, strlen(name) + 1);
}
static bool Few(int& counter) { return counter++ < LOG_REPEATS; }

// ---- the player ----
void* Player() { return *(void**)PLAYER_PTR; }
static void* Owner()  { void* p = Player(); return p ? (char*)p + PLAYER_AV_OWNER : nullptr; }
static int PermInt(int av) { void* o = Owner(); return ((OwnerInt_t)(*(void***)o)[VT_PERM_INT])(o, av); }
// A SPECIAL stat's OWN points. Seen live 2026-12-22: a bobblehead's +1 is inside the permanent value (base 5 +
// bobblehead = permanent 6), so the permanent value is own + world; only the base value is the player's own.
static int OwnInt(int av)  { void* o = Owner(); return ((OwnerInt_t)(*(void***)o)[VT_BASE_INT])(o, av); }
int Level()                { void* o = Owner(); return ((OwnerLevel_t)(*(void***)o)[VT_LEVEL])(o); }
static void ModSkill(int av, int by) { void* p = Player(); ((ModAV_t)(*(void***)p)[VT_PLAYER_MOD_AV])(p, av, (float)by, nullptr); }
static bool AnyMenu() { double r = 0; if (!g_menuMode) return true; g_menuMode(nullptr, nullptr, nullptr, &r); return r != 0; }
void Say(const char* line) { if (g_console) g_console->RunScriptLine(line, nullptr); }
static int Clamp(int v, int lo, int hi) { return v < lo ? lo : v > hi ? hi : v; }

static int Ceiling(int skill)   // skill = 0..13
{
    int stat = SKILL_STAT[skill];
    if (!stat) return SKILL_MAX;
    return Clamp(OwnInt(stat) + g_world[stat - AV_STRENGTH], 0, SPECIAL_MAX) * SKILL_PER_STAT;
}
static int Top(int skill) { int top = Ceiling(skill); return top > SKILL_MAX ? SKILL_MAX : top; }
static int SkillRoom()          // skill points that still fit under all the ceilings together
{
    int room = 0;
    for (int s = 0; s < AV_SKILLS; s++) { if (!SKILL_STAT[s]) continue; int free = Top(s) - PermInt(AV_FIRST_SKILL + s); if (free > 0) room += free; }
    return room;
}
static int SpecialSum() { int sum = 0; for (int av = AV_STRENGTH; av <= AV_LUCK; av++) sum += OwnInt(av); return sum; }
static int RoomForSpecial()     // points that can still be placed: the player's own + the world's points fill a stat
{
    int room = 0;
    for (int i = 0; i < 7; i++) { int free = SPECIAL_MAX - OwnInt(AV_STRENGTH + i) - g_world[i]; if (free > 0) room += free; }
    return room;
}

// ---- patch helpers ----
bool Same(DWORD at, const BYTE* expect, int n, const char* what)
{
    if (!memcmp((void*)at, expect, n)) return true;
    Log("%s: the bytes at 0x%08X are not the game's own (another add-on?): LEFT ALONE, this rule is OFF", what, at);
    return false;
}
bool Write(DWORD at, const void* bytes, int n)
{
    DWORD old;
    if (!VirtualProtect((void*)at, n, PAGE_EXECUTE_READWRITE, &old)) return false;
    memcpy((void*)at, bytes, n);
    VirtualProtect((void*)at, n, old, &old);
    FlushInstructionCache(GetCurrentProcess(), (void*)at, n);
    return true;
}
DWORD RepointCall(DWORD site, DWORD expect, void* to, const char* what)   // -> the old target, 0 = left alone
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
    int extra = LevelUpExtraPoints();               // lever 18: Educated
    int want = SKILL_POINTS_PER_LEVEL + extra + (int)g_state.carrySkill, give = want, room = -1, level = Level();
    if (g_tileSetFloat && level < LEVEL_CAP) { room = SkillRoom(); if (give > room) give = room; }   // lever 10 (a)
    g_state.carrySkill = (UINT32)(want - give);
    *value = (float)give;
    if (Few(n)) Log("lever 2: skill points this level-up: the game's sum %.0f -> %d (%d + %d from Educated + %d carried)", before, give,
                    SKILL_POINTS_PER_LEVEL, extra, want - SKILL_POINTS_PER_LEVEL - extra);
    if (room >= 0 && Few(n)) Log("lever 10: level %d, room under the ceilings %d: %d handed out, %u carried to the next level-up",
                                 level, room, give, g_state.carrySkill);
    if (room < 0 && Few(n)) Log("lever 10: off for this screen (%s): points may go above a ceiling, lever 6 banks them",
                                g_tileSetFloat ? "the level cap is reached, there is no later screen" : "its spots were left alone");
    if (g_state.carrySkill) { char line[160]; sprintf_s(line, "MessageEx \"%u skill point(s) find no room yet. They wait for your next level.\"", g_state.carrySkill); Say(line); }
}

// ---- LEVER 10 (b) and (c), LEVER 11: the two screens' rows ----
static int RowSkill(void* row)  // the level-up screen's row -> skill 0..13, -1 = not one of ours
{
    void* menu = *(void**)LEVELUP_MENU_PTR;
    if (!menu || !row || !g_listItem) return -1;
    int s = g_listItem((char*)menu + LEVELUP_SKILL_LIST, row) - AV_FIRST_SKILL;
    return s >= 0 && s < AV_SKILLS && SKILL_STAT[s] ? s : -1;
}
// (b) LevelUpMenu::InitLists, per row: step 1 the row is made, step 2 its base value is written (HERE, after the
// game's own write), step 3 the layout works out which arrows show. The ceiling goes into the row's own maximum.
static void __fastcall SkillRowGate(void* row, void*, DWORD trait, int value)
{
    static int n;
    static DWORD maxTrait;
    g_tileSetInt(row, trait, value);
    int s = Level() < LEVEL_CAP ? RowSkill(row) : -1;
    if (s < 0) return;
    if (!maxTrait) maxTrait = g_traitId("_MaxValue", -1);
    float before = g_tileGet(row, maxTrait);
    g_tileSetFloat(row, maxTrait, (float)Top(s), 1);
    if (Few(n)) Log("lever 10: the level-up row of %s (now %d): highest value %.0f -> %.0f", SKILL_NAME[s], value, before, g_tileGet(row, maxTrait));
}
// (c) LevelUpMenu::DoClick, arrows: step 1 "is this arrow shown" (HERE), step 2 the point is counted and written.
// Mouse, game pad and VR controller all come through this one check.
static unsigned char __fastcall ArrowShownGate(void* arrow, void*, DWORD trait)
{
    static int n;
    unsigned char shown = g_tileNonZero(arrow, trait);
    if (!shown || trait != TRAIT_VISIBLE || !arrow || Level() >= LEVEL_CAP) return shown;
    if ((int)g_tileGet(arrow, TRAIT_ID) != ARROW_UP) return shown;
    int s = RowSkill(*(void**)((char*)arrow + TILE_PARENT));
    if (s < 0) return shown;
    int have = PermInt(AV_FIRST_SKILL + s), top = Top(s);
    if (have < top) return shown;
    if (Few(n)) Log("lever 10: + on %s refused: %d is its ceiling (%d)", SKILL_NAME[s], have, top);
    return 0;
}
// LEVER 11. CharGenMenu::InitAttributeList, per row: step 1 own points and "added 0" are written, step 2 the number
// is drawn (HERE, just before the game's own draw), step 3 the layout works out which arrows show.
static void __fastcall AttrRowGate(void* menu, void*, void* row)
{
    static int n;
    DWORD extra = *(DWORD*)CHARGEN_EXTRA_TRAIT;
    int i = menu && row && g_listItem ? g_listItem((char*)menu + CHARGEN_ATTR_LIST, row) - AV_STRENGTH : -1;
    if (extra && i >= 0 && i < 7) {
        static DWORD baseTrait;
        if (!baseTrait) baseTrait = g_traitId("_BaseValue", -1);
        float before = g_tileGet(row, extra), gameBase = baseTrait ? g_tileGet(row, baseTrait) : -1;
        int own = OwnInt(AV_STRENGTH + i);
        if (baseTrait) g_tileSetFloat(row, baseTrait, (float)own, 1);   // or Done would write the world's point into the own points
        g_tileSetFloat(row, extra, (float)g_world[i], 1);
        if (Few(n)) Log("lever 11: the SPECIAL row of %s: the game's base %.0f -> own %d, the world's points shown beside them %.0f -> %.0f",
                        STAT_NAME[i], gameBase, own, before, g_tileGet(row, extra));
    }
    g_charGenShow(menu, row);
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
    for (int i = 0; i < 7; i++) b += sprintf_s(b, before + sizeof(before) - b, "%d ", OwnInt(AV_STRENGTH + i));
    for (int i = 0; i < 7; i++) { sprintf_s(line, "player.SetAV %s 0", STAT_NAME[i]); Say(line); }
    char after[64] = ""; b = after;
    for (int i = 0; i < 7; i++) b += sprintf_s(b, after + sizeof(after) - b, "%d ", OwnInt(AV_STRENGTH + i));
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
                if (!FromFile(ability, w.file)) continue;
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
        int av = AV_STRENGTH + i, own = OwnInt(av), over = own + g_world[i] - SPECIAL_MAX;
        if (over <= 0 || own <= 0) continue;
        int take = min(over, own);
        char line[160];
        sprintf_s(line, "player.SetAV %s %d", STAT_NAME[i], own - take); Say(line);
        int after = OwnInt(av);
        bool landed = after == own - take;
        if (landed) g_state.pendingSpecial += take;
        if (Few(n)) Log("lever 9: %s own %d + world %d = %d: own -> %d, %d free point(s) wait now%s", STAT_NAME[i], own, g_world[i],
                        own + g_world[i], after, g_state.pendingSpecial, landed ? "" : "  !! the stat did not move as asked: nothing counted");
        if (landed) { sprintf_s(line, "MessageEx \"%s is full. %d point(s) are yours to place elsewhere.\"", STAT_NAME[i], take); Say(line); }
    }
}

// ---- LEVER 12 ----
static void ClinicSellsAtTen()  // once, after the data is loaded: "own points == 10 / < 10" becomes "== 11 / < 11"
{
    // This function is only CALLED here, never changed, so another add-on's faster version of it in the same place
    // is fine (seen 2026-12-22: the test profile has one; the strict check switched this lever off). What it returns
    // is checked below: a form whose own id is the id asked for.
    if (memcmp((void*)FN_FORM_BY_ID, FORM_BY_ID_BYTES, sizeof(FORM_BY_ID_BYTES)) != 0)
        Log("lever 12: the form lookup at 0x%08X was rewritten by another add-on: used as it is, its answers are checked", FN_FORM_BY_ID);
    int lines = 0, changed = 0;
    for (DWORD id : CLINIC_LINES) {
        char* info = (char*)FormById(id);
        if (!info) { Log("lever 12: dialogue line %06X is not loaded: left alone", id); continue; }
        lines++;
        int here = 0, items = 0;
        for (void** node = (void**)(info + INFO_CONDITION_NODE); node && items < CONDITION_LIST_MAX; node = (void**)node[1], items++) {
            char* c = (char*)node[0];
            if (!c) continue;
            DWORD fn = *(WORD*)(c + COND_FUNCTION) & COND_FN_MASK, stat = *(DWORD*)(c + COND_PARAM);
            float* value = (float*)(c + COND_VALUE);
            if (fn != COND_FN_BASE_AV || stat < AV_STRENGTH || stat > AV_LUCK || (*(BYTE*)(c + COND_FLAGS) & COND_FLAG_GLOBAL) || *value != (float)SPECIAL_MAX) continue;
            *value = (float)(SPECIAL_MAX + 1);
            here++;
            Log("lever 12: line %06X: 'own %s (operator bits 0x%02X) %d' -> %.0f", id, STAT_NAME[stat - AV_STRENGTH], *(BYTE*)(c + COND_FLAGS) & 0xE0, SPECIAL_MAX, *value);
        }
        if (!here) Log("lever 12: line %06X has no 'own points against %d' condition (%d read): nothing changed there", id, SPECIAL_MAX, items);
        changed += here;
    }
    Log("lever 12: %d of %d clinic lines found, %d condition(s) changed (the clinic sells an implant at own 10; lever 9 frees the point)",
        lines, (int)(sizeof(CLINIC_LINES) / sizeof(DWORD)), changed);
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
        int sum = 0; for (int av = AV_STRENGTH; av <= AV_LUCK; av++) sum += OwnInt(av);
        if (sum) ZeroSpecial("something wrote them after the start screen");
    }
    UINT32 level = (UINT32)Level();
    if (level > g_state.levelSeen) {
        g_state.pendingSpecial += level - g_state.levelSeen;
        Log("lever 5: level %u -> %u: %u SPECIAL point(s) wait", g_state.levelSeen, level, g_state.pendingSpecial);
        g_state.levelSeen = level;
    }
    CountWorld();              // lever 9: also with a menu open (a book read from the Pip-Boy asks for its ceiling)
    bool menu = AnyMenu();
    StarterKitCheck(menu);     // lever 19
    if (menu) return;          // everything below waits until no menu is open (the level-up screen has closed)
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
static void OnSave(void*)
{
    static int n = 0;
    bool kept = g_ser && g_ser->WriteRecord(RECORD_TYPE, RECORD_VERSION, &g_state, sizeof(g_state));
    if (Few(n)) Log("state: %s", kept ? "saved with the game" : "!! NOT saved with the game");
}
static void OnNewGame(void*)
{
    memset(&g_state, 0, sizeof(g_state)); g_state.known = 1; g_state.levelSeen = 1; g_zeroGuard = 0;
    g_offered = 0; g_retryWait = 0; memset(g_world, 0, sizeof(g_world)); ArmorPoolReset();
    StarterKitLoaded(true);
    Log("state: new game: level 1, nothing given yet");
}
static void OnLoad(void*)
{
    memset(&g_state, 0, sizeof(g_state)); g_zeroGuard = 0;
    g_offered = 0; g_retryWait = 0; memset(g_world, 0, sizeof(g_world)); ArmorPoolReset();
    StarterKitLoaded(false);
    UINT32 type, version, length;
    while (g_ser && g_ser->GetNextRecordInfo(&type, &version, &length)) {
        bool whole = (version == 1 && length == STATE_SIZE_V1) || (version == 2 && length == STATE_SIZE_V2)
                  || (version == RECORD_VERSION && length == sizeof(g_state));
        if (type != RECORD_TYPE || !whole) continue;            // what an older record does not have stays 0
        g_ser->ReadRecordData(&g_state, length);
        StarterKitLoaded(version >= 3);
        Log("state: loaded (record version %u): level seen %u, %u point(s) waiting, start points %u, zeroed %u, %u skill point(s) carried, "
            "Educated gave %u, %u perk pick(s) wait, starter kit %u", version, g_state.levelSeen, g_state.pendingSpecial,
            g_state.startPointsGiven, g_state.specialZeroed, g_state.carrySkill, More().educatedGiven, More().perkPicksWaiting, More().kit);
    }
}

static void OnMessage(Message* m)
{
    switch (m->type) {
    case MSG_DEFERRED: SpecialFloorZero(); ScreenFloorZero(); ClinicSellsAtTen(); ArmorConditions(); break;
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
    nvse->SetOpcodeBase(OUR_NUMBER);
    g_ser->SetSaveCallback(me, OnSave); g_ser->SetLoadCallback(me, OnLoad); g_ser->SetNewGameCallback(me, OnNewGame);
    msg->RegisterListener(me, "NVSE", OnMessage);

    if (Same(FN_MENU_MODE, MENU_MODE_BYTES, sizeof(MENU_MODE_BYTES), "menu test")) g_menuMode = (MenuMode_t)FN_MENU_MODE;

    // levers 10 and 11 first: lever 2 asks whether lever 10's screen parts are in place
    bool tiles = Same(FN_LIST_ITEM, LIST_ITEM_BYTES, sizeof(LIST_ITEM_BYTES), "levers 10 and 11 (row -> actor value)")
              && Same(FN_TILE_GET, TILE_GET_BYTES, sizeof(TILE_GET_BYTES), "levers 10 and 11 (read a field)")
              && Same(FN_TILE_SET_FLOAT, TILE_SET_FLOAT_BYTES, sizeof(TILE_SET_FLOAT_BYTES), "levers 10 and 11 (write a field)")
              && Same(FN_TRAIT_ID, TRAIT_ID_BYTES, sizeof(TRAIT_ID_BYTES), "lever 10 (a field's number by name)");
    if (tiles) {
        g_listItem = (ListItem_t)FN_LIST_ITEM; g_tileGet = (TileGet_t)FN_TILE_GET; g_traitId = (TraitId_t)FN_TRAIT_ID;
        g_tileNonZero = (TileNonZero_t)FN_TILE_NONZERO; g_tileSetInt = (TileSetInt_t)FN_TILE_SET_INT; g_charGenShow = (CharGenShow_t)FN_CHARGEN_SHOW;
        // the + arrow's click is the one that counts: without it nothing is cut; without the row only the arrow's look is off
        bool row = RepointCall(CALL_SKILL_ROW_BASE, FN_TILE_SET_INT, (void*)&SkillRowGate, "lever 10 (the row's highest value)") != 0;
        bool arrow = RepointCall(CALL_ARROW_SHOWN, FN_TILE_NONZERO, (void*)&ArrowShownGate, "lever 10 (the + arrow)") != 0;
        if (arrow) g_tileSetFloat = (TileSetFloat_t)FN_TILE_SET_FLOAT;      // lever 2 cuts the points only when the click is refused
        Log("lever 10: %s (row %s, + arrow %s; the level-up screen refuses skill points above the ceiling, the rest is carried)",
            arrow ? "on" : "OFF: points may go above a ceiling, lever 6 banks them", row ? "on" : "left alone", arrow ? "on" : "left alone");
        bool attr = RepointCall(CALL_ATTR_ROW_SHOWN, FN_CHARGEN_SHOW, (void*)&AttrRowGate, "lever 11") != 0;
        Log("lever 11: %s (the SPECIAL screen shows own + world points)", attr ? "on" : "OFF: the screen shows the player's own points only");
    }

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
    ArmorPoolInstall();     // lever 13, in ngo_armor_pool.cpp
    PerkPageInstall();      // levers 16 to 18, in ngo_perk_page.cpp
    StarterKitInstall();    // lever 19, in ngo_starter_kit.cpp
    return true;
}
