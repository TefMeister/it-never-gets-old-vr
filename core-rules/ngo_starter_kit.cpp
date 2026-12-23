// ngo_starter_kit.cpp -- LEVER 19 (FO-035): ONE STARTER KIT FOR EVERYONE, ONCE, ON LEAVING VAULT 101 (Tefa 2026-12-23).
//
// The vault's exit door runs the last questions and ends the quest "Escape!" (CG04) about 15 seconds later (stage 200: 200
// experience, maybe a level-up). Step order: 1 the quest is completed -> 2 the level-up screen, if there is one, closes ->
// 3 OURS, at the next rule check: the five things go in, silently, with one message for all. That it was done goes into the
// save. Every thing is counted before and after, so the log shows whether it arrived.
// Only this quest counts: whoever starts in Goodsprings has Doc Mitchell's bag. A save that had left the vault before this rule
// existed gets nothing (it is long under way); one that is still inside gets the kit like everybody. The field repair kit
// (FO-047) joins the table once it exists.
#include "ngo_shared.h"

// ---- settings table: the kit (all of FalloutNV.esm) ----
struct KitItem { DWORD id; int count; const char* name; };
static const KitItem KIT[] = {
    { 0x015169,  5, "stimpaks" },
    { 0x0151A3,  3, "purified water" },
    { 0x004241, 30, "rounds for the 10mm pistol" },
    { 0x00000A,  5, "bobby pins" },
    { 0x00000F, 50, "caps" },
};
// ---- settings table: the quest ----
static const DWORD QUEST_ESCAPE    = 0x014E86;      // CG04 "Escape!", of:
static const char  QUEST_FILE[]    = "Fallout3.esm";    // its place in the load order is looked up
static const DWORD QUEST_FLAGS     = 0x3C;
static const BYTE  QUEST_COMPLETED = 0x02;
// ---- settings table: the game (FalloutNV.exe 1.4.0.525) ----
static const DWORD FN_ITEM_COUNT   = 0x00575610;    // thiscall (who, item) -> how many he carries
static const BYTE  ITEM_COUNT_BYTES[] = { 0x55, 0x8B, 0xEC, 0x83, 0xEC, 0x0C, 0x89, 0x4D, 0xF4, 0xC7, 0x45, 0xF8, 0x00, 0x00 };

enum { KIT_NOT_YET = 0, KIT_GIVEN = 1, KIT_TOO_LATE = 2 };      // MoreState::kit
typedef int (__thiscall* ItemCount_t)(void* who, void* item);
static ItemCount_t g_itemCount;
static bool  g_fromBefore;                          // this save's record is older than the kit: has he left the vault already?
static char* g_quest;
static bool  g_questLookedUp;

static char* VaultQuest()
{
    if (g_questLookedUp) return g_quest;
    g_questLookedUp = true;
    for (DWORD place = 0; place < 0xFF && !g_quest; place++) {
        void* form = FormById(place << 24 | QUEST_ESCAPE);
        if (form && FromFile(form, QUEST_FILE)) g_quest = (char*)form;
    }
    Log(g_quest ? "lever 19: on (the kit comes when \"Escape!\" is completed)" : "lever 19: OFF: the quest \"Escape!\" of %s was not found", QUEST_FILE);
    return g_quest;
}

void StarterKitLoaded(bool recordKnowsIt) { g_fromBefore = !recordKnowsIt; }

void StarterKitCheck(bool menuOpen)
{
    UINT32& kit = More().kit;
    if (kit != KIT_NOT_YET || !VaultQuest()) return;
    bool left = (*(BYTE*)(g_quest + QUEST_FLAGS) & QUEST_COMPLETED) != 0;
    if (g_fromBefore) {
        g_fromBefore = false;
        if (left) { kit = KIT_TOO_LATE; Log("lever 19: this save had left Vault 101 before the kit existed: nothing given"); return; }
    }
    if (!left || menuOpen) return;
    kit = KIT_GIVEN;
    void* player = Player();
    int arrived = 0;
    char line[160];
    for (const KitItem& k : KIT) {
        void* item = FormById(k.id);
        int before = item && g_itemCount ? g_itemCount(player, item) : -1;
        sprintf_s(line, "player.AddItem %08X %d 1", k.id, k.count);
        Say(line);
        int after = item && g_itemCount ? g_itemCount(player, item) : -1;
        bool ok = before >= 0 && after == before + k.count;
        arrived += ok;
        Log("lever 19: starter kit: %d %s: he had %d, has %d%s", k.count, k.name, before, after, ok ? "" : "  !! not what was asked for");
    }
    Log("lever 19: the starter kit is given: %d of %d things arrived", arrived, (int)(sizeof(KIT) / sizeof(KIT[0])));
    Say("MessageEx \"Starter kit: 5 stimpaks, 3 purified water, 30 rounds of 10mm, 5 bobby pins, 50 caps.\"");
}

void StarterKitInstall()
{
    if (Same(FN_ITEM_COUNT, ITEM_COUNT_BYTES, sizeof(ITEM_COUNT_BYTES), "lever 19 (how many does he carry)")) g_itemCount = (ItemCount_t)FN_ITEM_COUNT;
}
