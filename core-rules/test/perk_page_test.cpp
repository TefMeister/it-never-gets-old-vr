// perk_page_test.cpp -- runs the SHIPPED ngo_perk_page.cpp (lever 16) against made-up level-up screens, no game needed.
#include <cstdarg>
#include <cstdio>
#include <cstring>
#include "../ngo_perk_page.cpp"
static int g_level = 5, g_page = -1, g_picksSeen = -1, g_bad;
void  Log(const char* f, ...) { va_list a; va_start(a, f); printf("   "); vprintf(f, a); va_end(a); putchar('\n'); }
bool  Same(DWORD, const BYTE*, int, const char*) { return true; }
DWORD RepointCall(DWORD, DWORD expect, void*, const char*) { return expect; }
void* Player() { return (void*)0x1234; }
int   Level() { return g_level; }
static bool __fastcall FakePerkOk(char* perk, void*, void* who) { return who == Player() && perk[0]; }
static void __fastcall FakeSetPage(char* menu, void*, int page) { g_page = page; g_picksSeen = *(int*)(menu + MENU_PERK_PICKS); }

struct Screen {
    char menu[0x100]; char perk[3][0x60]; PerkNode extra[2];
    Screen(int perks, int picks) {
        memset(this, 0, sizeof *this);
        *(int*)(menu + MENU_PERK_PICKS) = picks;
        PerkNode* n = (PerkNode*)(menu + MENU_PERK_LIST);
        for (int i = 0; i < perks; i++) { n->perk = perk[i]; n->next = i + 1 < perks ? &extra[i] : 0; n = n->next; }
    }
    void set(int i, bool ok, int level) { perk[i][0] = ok; perk[i][PERK_MIN_LEVEL] = (char)level; }
    void go(int page, int want, const char* what) {
        g_page = -1; NextPage(menu, 0, page);
        bool ok = g_page == page && g_picksSeen == want;
        printf("%s  %s (picks %d, expected %d)\n", ok ? "PASS" : "FAIL", what, g_picksSeen, want); if (!ok) g_bad++;
    }
};
int main()
{
    g_setPage = (SetPage_t)&FakeSetPage; g_perkOk = (PerkOk_t)&FakePerkOk;
    { Screen s(3, 1); s.set(0, false, 2); s.set(1, false, 4); s.set(2, false, 2); s.go(1, 0, "no perk's requirements are met: nothing to pick, Done open");
      s.go(0, 0, "back to the skills: the number is left alone");
      s.set(1, true, 4); s.go(1, 1, "skill points just placed bring one into reach: the pick is back"); }
    { Screen s(3, 1); s.set(0, false, 2); s.set(1, true, 5); s.set(2, true, 9); s.go(1, 1, "one perk of exactly this level can be taken: the game's own 1"); }
    { Screen s(2, 1); s.set(0, true, 6); s.set(1, true, 50); s.go(1, 0, "requirements met but the level is too low for all: nothing to pick"); }
    g_level = 6;
    { Screen s(2, 0); s.set(0, true, 2); s.set(1, true, 2); s.go(1, 0, "a screen of a later level without picks gets none from the last one"); }
    { Screen s(0, 1); s.go(1, 1, "an empty list (greyed perks hidden by the ini): untouched, the game closes by itself"); }
    { Screen s(2, 2); s.set(0, false, 2); s.set(1, false, 2); s.go(1, 0, "two picks per level (another add-on), none in reach"); s.set(0, true, 2); s.go(1, 2, "... both come back"); }
    printf("RESULT: %s\n", g_bad ? "FAILED" : "every case passed"); return g_bad != 0;
}
