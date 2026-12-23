// perk_page_test.cpp -- runs the SHIPPED ngo_perk_page.cpp (levers 16 to 18) against made-up level-up screens, no game needed.
#include <cstdarg>
#include <cstdio>
#include <cstring>
#ifndef SOURCE
#define SOURCE "../ngo_perk_page.cpp"      // mutate_addon.py puts a copy with one mistake here
#endif
#include SOURCE
static int g_level = 5, g_page = -1, g_picksSeen = -1, g_bad, g_said;
static MoreState g_more;
MoreState& More() { return g_more; }
void  Log(const char* f, ...) { va_list a; va_start(a, f); printf("   "); vprintf(f, a); va_end(a); putchar('\n'); }
void  Say(const char* line) { g_said++; printf("   on screen: %s\n", line); }
bool  Same(DWORD, const BYTE*, int, const char*) { return true; }
DWORD RepointCall(DWORD, DWORD expect, void*, const char*) { return expect; }
static bool g_educated;
static unsigned char __fastcall FakeRank(void*, void*, void* perk, int) { return g_educated && perk == (void*)0x5678; }
static void* g_table[VT_PERK_RANK + 1];
static void** g_player = g_table;
void* Player() { return &g_player; }
void* FormById(DWORD id) { return id == PERK_EDUCATED ? (void*)0x5678 : nullptr; }
int   Level() { return g_level; }
static bool __fastcall FakePerkOk(char* perk, void*, void* who) { return who == Player() && perk[0]; }
static void __fastcall FakeSetPage(char* menu, void*, int page) { g_page = page; g_picksSeen = *(int*)(menu + MENU_PERK_PICKS); }
static bool __fastcall FakeIsMarked(void*, void*, void* tile) { return *(int*)tile != 0; }
static void __fastcall FakeUnmark(void*, void*, void* tile) { *(int*)tile = 0; }
static void __fastcall FakeClear(char* rows, void*, unsigned char) { for (RowNode* n = (RowNode*)(rows + 4); n && n->row; n = n->next) *(int*)n->row->tile = 0; }
static void check(bool ok, const char* what) { printf("%s  %s\n", ok ? "PASS" : "FAIL", what); if (!ok) g_bad++; }

struct Screen {
    char menu[0x100]; char perk[3][0x60]; PerkNode extra[2]; int mark[3]; Row row[3]; RowNode more[2];
    Screen(int perks, int picks, bool made = true) {
        memset(this, 0, sizeof *this);
        *(int*)(menu + MENU_PERK_PICKS) = picks;
        PerkNode* n = (PerkNode*)(menu + MENU_PERK_LIST);
        RowNode* r = (RowNode*)(menu + MENU_PERK_ROWS + 4);
        for (int i = 0; i < perks; i++) {
            n->perk = perk[i]; n->next = i + 1 < perks ? &extra[i] : 0; n = n->next;
            row[i].tile = &mark[i]; r->row = &row[i]; r->next = i + 1 < perks ? &more[i] : 0; r = r->next;
        }
        if (made) LevelUpExtraPoints();         // the game's own order: the points step runs while the screen is made
    }
    void set(int i, bool ok, int level) { perk[i][0] = ok; perk[i][PERK_MIN_LEVEL] = (char)level; }
    void go(int page, int want, int waits, const char* what) {
        g_page = -1; NextPage(menu, 0, page);
        bool ok = g_page == page && g_picksSeen == want && (int)g_more.perkPicksWaiting == waits;
        printf("%s  %s (picks %d, expected %d; waiting %u, expected %d)\n", ok ? "PASS" : "FAIL", what, g_picksSeen, want, g_more.perkPicksWaiting, waits); if (!ok) g_bad++;
    }
    void click(int i, int a, int b, int c, const char* what) {      // the game's own click: marked = off; else clear, then mark
        if (mark[i]) mark[i] = 0; else { MakeRoom(menu + MENU_PERK_ROWS, 0, 1); mark[i] = 1; }
        check(mark[0] == a && mark[1] == b && mark[2] == c, what);
    }
};
static void fresh(int level, int waiting = 0) { g_level = level; memset(&g_more, 0, sizeof g_more); g_more.perkPicksWaiting = waiting; g_said = 0; }
int main()
{
    static int perLevel = 1;
    g_levelsPerPerk = &perLevel; g_table[VT_PERK_RANK] = (void*)&FakeRank;
    g_setPage = (SetPage_t)&FakeSetPage; g_perkOk = (PerkOk_t)&FakePerkOk;
    g_clearMarks = (ClearMarks_t)&FakeClear; g_isMarked = (IsMarked_t)&FakeIsMarked; g_unmark = (Unmark_t)&FakeUnmark;
    puts("-- lever 16: never more picks than perks in reach");
    fresh(5);
    { Screen s(3, 1); s.set(0, false, 2); s.set(1, false, 4); s.set(2, false, 2); s.go(1, 0, 1, "no perk's requirements are met: nothing to pick, Done open");
      s.go(0, 0, 1, "back to the skills: the numbers are left alone");
      s.set(1, true, 4); s.go(1, 1, 0, "skill points just placed bring one into reach: the pick is back, nothing waits"); }
    fresh(5); { Screen s(3, 1); s.set(0, false, 2); s.set(1, true, 5); s.set(2, true, 9); s.go(1, 1, 0, "one perk of exactly this level can be taken: the game's own 1"); }
    fresh(5); { Screen s(2, 1); s.set(0, true, 6); s.set(1, true, 50); s.go(1, 0, 1, "requirements met but the level is too low for all: nothing to pick"); }
    fresh(6); { Screen s(2, 0); s.set(0, true, 2); s.set(1, true, 2); s.go(1, 0, 0, "a screen without picks gets none by itself"); }
    fresh(6); { Screen s(0, 1); s.go(1, 1, 1, "an empty list (greyed perks hidden by the ini): the game closes by itself, the pick waits"); check(g_said == 1, "... and it is said once"); }
    fresh(6); { Screen s(2, 2); s.set(0, false, 2); s.set(1, false, 2); s.go(1, 0, 2, "two picks per level (another add-on), none in reach"); s.set(0, true, 2); s.set(1, true, 2); s.go(1, 2, 0, "... both come back"); }

    puts("-- lever 17: a pick waits for the next level-up");
    fresh(5); { Screen s(2, 1); s.go(1, 0, 1, "level 5: nothing in reach, the pick waits"); s.go(2, 0, 1, "... Done"); check(g_said == 1, "... and it is said once"); }
    g_level = 6; { Screen s(3, 1); s.set(0, true, 2); s.set(1, true, 2); s.set(2, true, 2); s.go(1, 2, 0, "level 6: this level's pick and the waiting one");
      s.go(0, 2, 0, "... back"); s.go(1, 2, 0, "... and Continue again: still 2, not 3");
      s.click(0, 1, 0, 0, "first click marks one"); s.click(1, 1, 1, 0, "second click marks another, the first stays");
      s.click(2, 0, 1, 1, "a third click takes the place of one"); s.click(1, 0, 0, 1, "a click on a marked one takes its mark off");
      s.click(0, 1, 0, 1, "... and there is room again"); s.go(2, 2, 0, "Done"); check(g_said == 1, "nothing waits: nothing is said"); }
    g_level = 7; { Screen s(3, 1); s.set(0, true, 2); s.set(1, true, 2); s.set(2, true, 2); s.go(1, 1, 0, "level 7: back to one");
      s.click(0, 1, 0, 0, "one pick: a click marks"); s.click(1, 0, 1, 0, "one pick: the next click moves the mark, the game's own way"); }
    fresh(9, 3); { Screen s(3, 1); s.set(0, true, 2); s.set(1, true, 2); s.go(1, 2, 2, "three waiting and one new, two in reach: 2 now, 2 wait"); }
    fresh(9, 1); { Screen s(3, 1); s.set(0, true, 2); s.set(1, true, 2); g_clearMarks = nullptr; s.go(1, 1, 1, "the click left alone (another add-on sits there): one now, one waits"); g_clearMarks = (ClearMarks_t)&FakeClear; }
    perLevel = 2;
    fresh(7, 1); { Screen s(0, 1); s.go(1, 1, 1, "a perk every 2nd level, level 7: this level brings none, the old one still waits"); }
    fresh(8, 1); { Screen s(0, 1); s.go(1, 1, 2, "... level 8 with an empty list: this level's pick waits too"); }
    perLevel = 1;
    fresh(12, 1); { Screen s(2, 1); s.set(0, true, 2); s.set(1, true, 2); s.go(1, 2, 0, "a loaded save's waiting pick is used"); }

    puts("-- lever 18: Educated");
    fresh(5); check(LevelUpExtraPoints() == 0 && g_more.educatedGiven == 0, "without the perk: nothing");
    g_educated = true;
    { int sum = 0, first = LevelUpExtraPoints(); sum = first; for (int i = 0; i < 45; i++) sum += LevelUpExtraPoints();
      check(first == 1, "with it: 1 at a level-up"); check(sum == 23 && g_more.educatedGiven == 23, "46 level-ups: 23 in all, never more"); }
    printf("RESULT: %s\n", g_bad ? "FAILED" : "every case passed"); return g_bad != 0;
}
