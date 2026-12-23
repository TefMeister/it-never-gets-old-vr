// starter_kit_test.cpp -- runs the SHIPPED ngo_starter_kit.cpp (lever 19) through made-up starts, no game needed.
#include <cstdarg>
#include <cstdio>
#include <cstring>
#ifndef SOURCE
#define SOURCE "../ngo_starter_kit.cpp"
#endif
#include SOURCE
static int g_bad, g_messages, g_lines;
static MoreState g_more;
struct FakeForm { DWORD id; const char* file; char body[0x60]; int have; };
static FakeForm g_items[] = { { 0x15169, "FalloutNV.esm" }, { 0x151A3, "FalloutNV.esm" }, { 0x4241, "FalloutNV.esm" }, { 0xA, "FalloutNV.esm" }, { 0xF, "FalloutNV.esm" } };
static FakeForm g_other = { 0x02014E86, "SomethingElse.esm" }, g_escape = { 0x07014E86, "Fallout3.esm" };
static bool g_escapeThere = true;
MoreState& More() { return g_more; }
void  Log(const char* f, ...) { va_list a; va_start(a, f); printf("   "); vprintf(f, a); va_end(a); putchar('\n'); }
bool  Same(DWORD, const BYTE*, int, const char*) { return true; }
void* Player() { return (void*)0x1234; }
static FakeForm* Of(void* form) { return (FakeForm*)((char*)form - offsetof(FakeForm, body)); }
void* FormById(DWORD id)
{
    for (FakeForm& f : g_items) if (f.id == id) return f.body;
    return id == g_other.id ? g_other.body : id == g_escape.id && g_escapeThere ? g_escape.body : nullptr;
}
bool  FromFile(void* form, const char* name) { return !_stricmp(Of(form)->file, name); }
void  Say(const char* line)
{
    DWORD id; int n, silent = 0; g_lines++;
    if (sscanf_s(line, "player.AddItem %lx %d %d", &id, &n, &silent) == 3 && silent == 1) { for (FakeForm& f : g_items) if (f.id == id) f.have += n; }
    else if (!strncmp(line, "MessageEx ", 10)) g_messages++;
}
static int __fastcall FakeCount(void* who, void*, void* item) { return who == Player() ? Of(item)->have : -100; }

static void start(bool recordKnowsIt, UINT32 kit, bool left)
{
    memset(&g_more, 0, sizeof g_more); g_more.kit = kit; g_messages = g_lines = 0;
    for (FakeForm& f : g_items) f.have = 2;
    g_escape.body[QUEST_FLAGS] = (char)(left ? 0x03 : 0x01); g_other.body[QUEST_FLAGS] = 0x02;
    StarterKitLoaded(recordKnowsIt);
}
static bool has(int a, int b, int c, int d, int e) { int w[] = { a, b, c, d, e }; for (int i = 0; i < 5; i++) if (g_items[i].have != w[i]) return false; return true; }
static void check(bool ok, const char* what) { printf("%s  %s\n", ok ? "PASS" : "FAIL", what); if (!ok) g_bad++; }
int main()
{
    g_itemCount = (ItemCount_t)&FakeCount;
    start(true, 0, false); StarterKitCheck(false); check(g_lines == 0 && !g_more.kit, "a new game, still in the vault: nothing");
    g_escape.body[QUEST_FLAGS] |= 2;
    StarterKitCheck(true); check(g_lines == 0 && !g_more.kit, "the vault is behind him but a menu is open (the level-up screen): it waits");
    StarterKitCheck(false); check(has(7, 5, 32, 7, 52), "the menu is closed: 5 stimpaks, 3 water, 30 rounds, 5 pins, 50 caps on top of what he had");
    check(g_messages == 1 && g_more.kit == 1, "... one message, and the save knows it");
    StarterKitCheck(false); StarterKitCheck(false); check(has(7, 5, 32, 7, 52), "never a second time");
    start(true, 1, true); StarterKitCheck(false); check(has(2, 2, 2, 2, 2), "a save made after the kit: nothing more");
    start(true, 0, true); StarterKitCheck(false); check(has(7, 5, 32, 7, 52), "a save made in the moment between the quest's end and the kit: it still comes");
    start(false, 0, true); StarterKitCheck(true); check(g_more.kit == 2, "a save from before this rule, long outside: marked at the first check, menu or not");
    StarterKitCheck(false); check(g_lines == 0, "... and nothing is given");
    start(false, 0, false); StarterKitCheck(false); check(!g_more.kit, "a save from before this rule, still inside: nothing yet");
    g_escape.body[QUEST_FLAGS] |= 2; StarterKitCheck(false); check(has(7, 5, 32, 7, 52), "... and the kit when he leaves");
    g_escapeThere = false; g_quest = nullptr; g_questLookedUp = false;
    start(true, 0, true); StarterKitCheck(false); check(g_lines == 0 && !g_more.kit, "no Fallout 3 in the list (same number, another file): the rule is off");
    printf("RESULT: %s\n", g_bad ? "FAILED" : "every case passed"); return g_bad != 0;
}
