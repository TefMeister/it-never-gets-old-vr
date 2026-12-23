// ngo_perk_page.cpp -- what a level-up hands out beyond the plain 6 skill points and one perk.   [ID FO-029 FO-040 FO-050]
//
// LEVER 16 (FO-029): THE LEVEL-UP SCREEN CAN ALWAYS BE LEFT.
// This list gives a perk at every level (TTW: iLevelsPerPerk 1) and everything starts at 0, so there are level-ups at
// which no perk can be taken yet: a character who spreads the points, or puts them into Agility, Perception or Luck
// first, meets one at level 5 (tools/core_rules/perk_reach.py). The game lists the perks out of reach greyed out, and
// its "Done" button is only alive once as many perks are picked as there are picks (menus\levelup_menu.xml). Nothing
// to pick = no way out of the screen. So there are never more picks than perks that can be taken.
//
// LEVER 17 (FO-050): A PICK THAT FINDS NOTHING TO TAKE WAITS FOR THE NEXT LEVEL-UP (Tefa 2026-12-23).
// Step order: 1 the screen is made (picks = 1) -> 2 the player places the skill points
// and presses Continue -> 3 OURS, in front of the game's "go to this page": picks = those on the page + the waiting ones,
// but never more than there are perks in reach; the rest waits -> 4 the game's own page switch copies the number into
// the screen. Worked out anew at every Continue (the sum of the two never changes in one screen), because the skill points just placed
// can bring a perk into reach. The greyed list stays to look at. The test for "can be taken" is the one the game greys
// the list with (0x007864E0). Two picks in one screen need one more thing: a click on a perk first takes the mark off
// EVERY other perk (0x00785B2C). Ours stands there: while there is room it clears nothing, and with all picks used the
// newest click takes the place of one. Closing the screen gives a rank for every marked perk (0x007851D0): the game's own.
//
// LEVER 18 (FO-040): EDUCATED GIVES 1 EXTRA SKILL POINT PER LEVEL-UP, UNTIL 23 ARE GIVEN (Tefa 2026-12-23).
// Asked by lever 2 at the step that writes the 6, before the room under the ceilings is looked at. 983 points from the
// world + 294 from level-ups + these 23 = 1,300: every skill at 100.
#include "ngo_shared.h"

// ---- settings table: the rule ----
static const int   EDUCATED_POINTS = 1, EDUCATED_TOTAL = 23;
static const int   LAST_LEVEL      = 50;            // the plugin's level cap: a pick left over there has no later screen

// ---- settings table: the game (FalloutNV.exe 1.4.0.525) ----
static const DWORD PERK_EDUCATED   = 0x031DD8;      // FalloutNV.esm
static const DWORD CALL_NEXT_PAGE  = 0x00785CF6;    // the level-up screen's Continue: calls the page switch
static const DWORD FN_SET_PAGE     = 0x00785830;    // thiscall (screen, page)
static const DWORD FN_PERK_OK      = 0x00785150;    // thiscall (perk, who) -> its requirements are met
static const BYTE  PERK_OK_BYTES[] = { 0x55, 0x8B, 0xEC, 0x83, 0xEC, 0x08, 0x89, 0x4D, 0xF8, 0x6A, 0x00, 0x8D, 0x45, 0xFF };
static const DWORD CALL_CLEAR_MARKS = 0x00785B2C, FN_CLEAR_MARKS = 0x00787850;   // a click on a perk: "take every mark off"
static const DWORD FN_IS_MARKED    = 0x007877A0;    // thiscall (list, tile)
static const BYTE  IS_MARKED_BYTES[] = { 0x55, 0x8B, 0xEC, 0x6A, 0xFF, 0x68, 0xFE, 0xBB, 0xF0, 0x00 };
static const DWORD FN_UNMARK       = 0x00787C20;    // thiscall (list, tile)
static const BYTE  UNMARK_BYTES[]  = { 0x55, 0x8B, 0xEC, 0x51, 0x89, 0x4D, 0xFC, 0x6A, 0x01, 0x8B, 0x45, 0x08 };
static const DWORD LEVELS_PER_PERK = 0x011CD074;    // the setting iLevelsPerPerk { table, value, name }
static const DWORD SETTING_VALUE   = 0x04;
static const int   PERK_PAGE       = 1;
static const int   MENU_PERK_PICKS = 0x60;          // picks on the perk page
static const int   MENU_PERK_ROWS  = 0x94;          // the perk page's list; its first row sits 4 further
static const int   MENU_PERK_LIST  = 0xC4;          // the perks shown: { perk, next }
static const int   PERK_MIN_LEVEL  = 0x39;
static const int   VT_PERK_RANK    = 0x4A0 / 4;     // PlayerCharacter virtual (perk, 0) -> how many ranks he has

typedef void (__thiscall* SetPage_t)(void* menu, int page);
typedef bool (__thiscall* PerkOk_t)(void* perk, void* who);
typedef void (__thiscall* ClearMarks_t)(void* list, unsigned char);
typedef bool (__thiscall* IsMarked_t)(void* list, void* tile);
typedef void (__thiscall* Unmark_t)(void* list, void* tile);
typedef unsigned char (__thiscall* PerkRank_t)(void* player, void* perk, int zero);
static SetPage_t    g_setPage;
static PerkOk_t     g_perkOk;
static ClearMarks_t g_clearMarks;                   // set = more than one perk can be marked in one screen
static IsMarked_t   g_isMarked;
static Unmark_t     g_unmark;
static const int*   g_levelsPerPerk = (const int*)(LEVELS_PER_PERK + SETTING_VALUE);
struct PerkNode { char* perk; PerkNode* next; };
struct Row      { void* tile; void* perk; };
struct RowNode  { Row* row; RowNode* next; };

// ---- LEVER 18 ----
int LevelUpExtraPoints()
{
    UINT32& given = More().educatedGiven;
    void* perk = given < EDUCATED_TOTAL ? FormById(PERK_EDUCATED) : nullptr;
    void* player = Player();
    if (!perk || !player || !((PerkRank_t)(*(void***)player)[VT_PERK_RANK])(player, perk, 0)) return 0;
    given += EDUCATED_POINTS;
    Log("lever 18: Educated: +%d skill point (%u of %d given)", EDUCATED_POINTS, given, EDUCATED_TOTAL);
    return EDUCATED_POINTS;
}

// ---- LEVERS 16 and 17 ----
static int PerksInReach(void* menu, int* shown)
{
    int can = 0, level = Level();
    void* player = Player();
    *shown = 0;
    for (PerkNode* n = (PerkNode*)((char*)menu + MENU_PERK_LIST); n && n->perk; n = n->next) {
        (*shown)++;
        if (*(signed char*)(n->perk + PERK_MIN_LEVEL) <= level && g_perkOk(n->perk, player)) can++;
    }
    return can;
}

static void SayWhatWaits(int level)
{
    int n = (int)More().perkPicksWaiting;
    if (!n) return;
    char line[160];
    if (level >= LAST_LEVEL) sprintf_s(line, "MessageEx \"%d perk pick(s) found nothing to take, and this was the last level.\"", n);
    else sprintf_s(line, "MessageEx \"No perk is in reach for %d pick(s). They wait for your next level.\"", n);
    Say(line);
}

static void __fastcall NextPage(void* menu, void*, int page)
{
    int level = Level();
    if (page == PERK_PAGE) {
        int* picks = (int*)((char*)menu + MENU_PERK_PICKS);
        int shown, can = PerksInReach(menu, &shown);
        int per = *g_levelsPerPerk, waited = (int)More().perkPicksWaiting;
        int own = shown || per <= 1 || level % per == 0 ? *picks : 0;       // no list = maybe not a level that brings a perk
        int all = own + waited, now = all < can ? all : can;                // the sum stays the same over Back and Continue
        if (!g_clearMarks && now > 1) now = 1;      // only one can be marked: more would leave Done dead
        if (shown) *picks = now;                    // an empty list has no page: the game closes the screen by itself
        else now = 0;
        More().perkPicksWaiting = (UINT32)(all - now);
        Log("levers 16, 17: level %d: %d of %d perks shown can be taken; picks: %d on the page + %d waiting -> %d now, %d wait%s", level, can,
            shown, own, waited, now, all - now, now ? "" : ": Done is open without a pick");
        if (!shown) SayWhatWaits(level);
    } else if (page > PERK_PAGE) SayWhatWaits(level);       // Done: the screen closes
    g_setPage(menu, page);
}

// A click on a perk that can be taken: step 1 the marks come off (HERE), step 2 the one clicked is marked, step 3 the
// marks are counted and Done wakes up when they are as many as the picks.
static void __fastcall MakeRoom(void* rows, void*, unsigned char onlyShown)
{
    int picks = *(int*)((char*)rows - MENU_PERK_ROWS + MENU_PERK_PICKS), marked = 0;
    if (picks <= 1) { g_clearMarks(rows, onlyShown); return; }
    RowNode* first = (RowNode*)((char*)rows + 4);
    for (RowNode* n = first; n && n->row; n = n->next) if (g_isMarked(rows, n->row->tile)) marked++;
    for (RowNode* n = first; marked >= picks && n && n->row; n = n->next)
        if (g_isMarked(rows, n->row->tile)) { g_unmark(rows, n->row->tile); marked--; }
}

void PerkPageInstall()
{
    if (!Same(FN_PERK_OK, PERK_OK_BYTES, sizeof(PERK_OK_BYTES), "lever 16 (can this perk be taken)")) return;
    g_perkOk = (PerkOk_t)FN_PERK_OK;
    g_setPage = (SetPage_t)FN_SET_PAGE;             // before the first call can come through us
    g_isMarked = (IsMarked_t)FN_IS_MARKED; g_unmark = (Unmark_t)FN_UNMARK;
    if (Same(FN_IS_MARKED, IS_MARKED_BYTES, sizeof(IS_MARKED_BYTES), "lever 17 (is this perk marked)")
        && Same(FN_UNMARK, UNMARK_BYTES, sizeof(UNMARK_BYTES), "lever 17 (take one mark off)")
        && RepointCall(CALL_CLEAR_MARKS, FN_CLEAR_MARKS, (void*)&MakeRoom, "lever 17 (more than one pick)"))
        g_clearMarks = (ClearMarks_t)FN_CLEAR_MARKS;
    if (RepointCall(CALL_NEXT_PAGE, FN_SET_PAGE, (void*)&NextPage, "levers 16 and 17"))
        Log("lever 16: on (a level-up with no perk in reach can be left); lever 17: on (its pick waits; %s)",
            g_clearMarks ? "several can be used in one level-up" : "ONE per level-up, the click was left alone");
}
