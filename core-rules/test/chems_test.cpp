// chems_test.cpp -- runs the SHIPPED ngo_chems.cpp (lever 20) against made-up running effects, no game needed.
// The numbers wanted are the table Tefa said yes to (docs/chems-proposal.md), not worked out here.
#include <cmath>
#include <cstdarg>
#include <cstdio>
#include <cstring>
#ifndef SOURCE
#define SOURCE "../ngo_chems.cpp"
#endif
#include SOURCE
static int g_bad; static bool g_creature;
void Log(const char* f, ...) { va_list a; va_start(a, f); printf("   "); vprintf(f, a); va_end(a); putchar('\n'); }
bool IsCreature(void*) { return g_creature; }

enum { DR = 18, DT = 76, POTION = 7, ABILITY = 4, ENCHANTMENT = 6 };
struct Effect { char body[0x50]; };
static Effect g_effects[8]; static EffectNode g_nodes[8]; static int g_count;
static EffectNode* __fastcall FakeList(void* part) { return part && g_count ? g_nodes : nullptr; }
static void* g_table[3] = { nullptr, nullptr, (void*)&FakeList };
static char g_actor[0x100];
static char* add(int av, float size, int kind = POTION)
{
    char* e = g_effects[g_count].body; memset(e, 0, sizeof(Effect));
    *(DWORD*)e = VALUE_EFFECT_TABLE; e[0x10] = e[0x11] = 1; *(float*)(e + 0x1C) = size; *(int*)(e + 0x2C) = kind; *(int*)(e + 0x48) = av;
    *(float*)(e + 0x04) = 12.0f; *(float*)(e + 0x20) = 240.0f;       // the time passed and how long it lasts: never to be taken for its size
    g_nodes[g_count].effect = e; g_nodes[g_count].next = nullptr; if (g_count) g_nodes[g_count - 1].next = &g_nodes[g_count];
    g_count++; return e;
}
static void hits(float a, float b, float c, const char* what)       // a hit of 10, of 30, of 60
{
    const float in[3] = { 10, 30, 60 }, want[3] = { a, b, c }; float got[3]; bool ok = true; const char* why = "";
    for (int i = 0; i < 3; i++) { got[i] = AfterProtection(g_actor, in[i], &why); ok &= fabsf(got[i] - want[i]) < 0.001f; }
    ok &= (why[0] != 0) == (want[2] != 60);
    printf("%s  %-62s 10 -> %.1f, 30 -> %.1f, 60 -> %.1f   %s\n", ok ? "PASS" : "FAIL", what, got[0], got[1], got[2], why); if (!ok) g_bad++;
    g_count = 0; g_creature = false;
}
int main()
{
    *(void***)(g_actor + 0x94) = g_table; g_on = true;
    hits(10, 30, 60, "nothing running");
    add(DR, 25);                hits(7.5f, 22.5f, 45, "Med-X, Slasher");
    add(DR, 35);                hits(6.5f, 19.5f, 39, "Battle Brew");
    add(DR, 25); add(DR, 35);   hits(5, 15, 30, "Med-X and Battle Brew: the brake at half");
    add(DT, 2);                 hits(8, 28, 58, "whiskey, tequila, Nuka-Cola Quartz");
    add(DT, 3);                 hits(7, 27, 57, "large tequila, Datura Hide");
    add(DT, 15, ABILITY);       hits(2, 15, 45, "Nerd Rage: a fifth of a small hit still gets through");
    add(DR, 25); add(DT, 2);    hits(5.5f, 20.5f, 43, "Med-X and whiskey: the per cents first, then the points");
    add(DR, 33, ABILITY);       hits(6.7f, 20.1f, 40.2f, "Companion Suite");
    add(DT, 15, ABILITY)[0x10] = 0;             hits(10, 30, 60, "Nerd Rage with more health than a fifth: its condition fails");
    add(DR, 25)[0x11] = 0;                      hits(10, 30, 60, "taken but not started yet");
    add(DR, 25)[0x12] = 1;                      hits(10, 30, 60, "run out (one mark)");
    add(DR, 25)[0x13] = 1;                      hits(10, 30, 60, "run out (the other mark)");
    add(DR, 25, ENCHANTMENT);                   hits(10, 30, 60, "a worn thing's enchantment: the armor's side");
    add(16, 25); add(24, 5);                    hits(10, 30, 60, "effects on other values (health, luck)");
    *(DWORD*)add(DR, 25) = 0x12345678;          hits(10, 30, 60, "another class of effect with an 18 in that place");
    add(DR, -5, ENCHANTMENT); add(DR, 25);      hits(7.5f, 22.5f, 45, "the Tenderizer's -5 is an enchantment: Med-X stays whole");
    add(DR, -30, 0); add(DR, 25);               hits(10, 30, 60, "more taken away than given: never a bigger hit");
    add(DT, -4, 0); add(DR, 25);                hits(7.5f, 22.5f, 45, "points below nothing do not eat into the per cents");
    add(DR, 25); g_creature = true;             hits(10, 30, 60, "a creature or robot: its own rule, not this one");
    add(DR, 25); g_on = false;                  hits(10, 30, 60, "the rule is off");
    const char* why; g_on = true; add(DR, 25);
    bool ok = AfterProtection(g_actor, 0, &why) == 0 && !why[0]; printf("%s  no damage stays no damage\n", ok ? "PASS" : "FAIL"); if (!ok) g_bad++;
    printf("RESULT: %s\n", g_bad ? "FAILED" : "every case passed"); return g_bad != 0;
}
