// ngo_perk_page.cpp -- LEVER 16 (FO-029): THE LEVEL-UP SCREEN CAN ALWAYS BE LEFT.
//
// This list gives a perk at every level (TTW: iLevelsPerPerk 1) and everything starts at 0, so there are level-ups at
// which no perk can be taken yet: a character who spreads the points, or puts them into Agility, Perception or Luck
// first, meets one at level 5 (tools/core_rules/perk_reach.py). The game lists the perks out of reach greyed out, and
// its "Done" button is only alive once as many perks are picked as there are picks (menus\levelup_menu.xml). Nothing
// to pick = no way out of the screen.
//
// Step order: 1 the screen is made (picks = 1) -> 2 the player places the skill points and presses Continue -> 3 OURS,
// in front of the game's "go to this page": no perk in the list can be taken -> picks = 0 -> 4 the game's own page
// switch copies the number into the screen, 0 picked of 0, and Done is alive. Asked anew at every Continue, because the
// skill points just placed can bring a perk into reach: then the pick is given back. The greyed list stays to look at.
// The test for "can be taken" is the one the game greys the list with (0x007864E0).
#include "ngo_shared.h"

static const DWORD CALL_NEXT_PAGE  = 0x00785CF6;    // the level-up screen's Continue: calls the page switch
static const DWORD FN_SET_PAGE     = 0x00785830;    // thiscall (screen, page)
static const DWORD FN_PERK_OK      = 0x00785150;    // thiscall (perk, who) -> its requirements are met
static const BYTE  PERK_OK_BYTES[] = { 0x55, 0x8B, 0xEC, 0x83, 0xEC, 0x08, 0x89, 0x4D, 0xF8, 0x6A, 0x00, 0x8D, 0x45, 0xFF };
static const int   PERK_PAGE       = 1;
static const int   MENU_PERK_PICKS = 0x60;          // picks on the perk page
static const int   MENU_PERK_LIST  = 0xC4;          // the perks shown: { perk, next }
static const int   PERK_MIN_LEVEL  = 0x39;

typedef void (__thiscall* SetPage_t)(void* menu, int page);
typedef bool (__thiscall* PerkOk_t)(void* perk, void* who);
static SetPage_t g_setPage;
static PerkOk_t  g_perkOk;
struct PerkNode { char* perk; PerkNode* next; };
static int g_heldPicks, g_heldLevel;                // what we took away, and at which level-up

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

static void __fastcall NextPage(void* menu, void*, int page)
{
    if (page == PERK_PAGE) {
        int* picks = (int*)((char*)menu + MENU_PERK_PICKS);
        int shown, can = PerksInReach(menu, &shown), level = Level();
        if (shown && !can && *picks > 0) {
            g_heldPicks = *picks; g_heldLevel = level; *picks = 0;
            Log("lever 16: level %d: none of the %d perks shown can be taken: Done is open without a pick", level, shown);
        } else if (can && *picks == 0 && g_heldPicks && g_heldLevel == level) {
            *picks = g_heldPicks; g_heldPicks = 0;
            Log("lever 16: level %d: %d of %d perks can be taken now: the pick is back", level, can, shown);
        }
    }
    g_setPage(menu, page);
}

void PerkPageInstall()
{
    if (!Same(FN_PERK_OK, PERK_OK_BYTES, sizeof(PERK_OK_BYTES), "lever 16 (can this perk be taken)")) return;
    g_perkOk = (PerkOk_t)FN_PERK_OK;
    g_setPage = (SetPage_t)FN_SET_PAGE;             // before the first call can come through us
    if (RepointCall(CALL_NEXT_PAGE, FN_SET_PAGE, (void*)&NextPage, "lever 16"))
        Log("lever 16: on (a level-up with no perk in reach can be left)");
}
