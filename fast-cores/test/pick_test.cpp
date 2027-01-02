// pick_test.cpp -- the choice of ngo_fast_cores, tried without the game.
#include <stdio.h>
#include "../ngo_fast_cores_pick.h"
static int bad; static void Is(const char* what, int got, int want) { if (got != want) bad++; printf("%s %s (%d)\n", got == want ? "ok  " : "BAD ", what, got); }
int main()
{
    Core mixed[20], alike[16]; unsigned long fast[64];
    for (int i = 0; i < 20; i++) mixed[i] = { 256ul + i, (unsigned char)(i < 12 ? 1 : 0) };      // an i5-14600K: 12 fast halves, 8 slow cores
    for (int i = 0; i < 16; i++) alike[i] = { 256ul + i, 0 };                                     // a processor with one kind of core
    unsigned long slow1[] = { 274 }, fast1[] = { 258 }, both[] = { 258, 274 }, strange[] = { 999 };
    Is("put on a slow core: all twelve fast ones instead", FastInstead(mixed, 20, slow1, 1, fast), 12);
    Is("   the first is the first fast one", (int)fast[0], 256); Is("   the last is the last fast one", (int)fast[11], 267);
    Is("put on a fast core: left alone", FastInstead(mixed, 20, fast1, 1, fast), 0);
    Is("a slow one among them: the fast ones instead", FastInstead(mixed, 20, both, 2, fast), 12);
    Is("nobody chose: left alone", FastInstead(mixed, 20, nullptr, 0, fast), 0);
    Is("a name Windows does not list: left alone", FastInstead(mixed, 20, strange, 1, fast), 0);
    Is("all cores alike: left alone", FastInstead(alike, 16, slow1, 1, fast), 0);
    printf(bad ? "%d BAD\n" : "all good\n", bad); return bad;
}
