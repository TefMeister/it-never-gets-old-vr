// gate_test.cpp -- the gate's decision, tried without the game.
#include <stdio.h>
#include "../ngo_sway_gate.h"
static int bad = 0, n = 0;
static void Is(const char* what, bool got, bool want) { n++; if (got != want) { bad++; printf("WRONG  %s: %d, wanted %d\n", what, got, want); } }
int main()
{
    SwayRange r = { 900, 3000, 0.26f };
    SwayView v = { { 100, 200, 50 }, { 0, 1, 0 }, true };
    auto at = [&](float x, float y, float z, float rad) { float c[3] = { 100 + x, 200 + y, 50 + z }; return SwayWanted(c, rad, v, r); };
    Is("straight ahead", at(0, 2000, 300, 400), true);
    Is("behind", at(0, -2000, 300, 400), false);
    Is("just behind the shoulder, close", at(0, -700, 300, 400), true);
    Is("too far ahead", at(0, 3600, 300, 400), false);
    Is("its near side still in range", at(0, 3300, 0, 400), true);
    Is("beside, out of view", at(2500, 0, 0, 300), false);
    Is("at the edge of a headset's view (55 degrees)", at(2048, 1434, 0, 300), true);
    Is("a big crown reaching into view", at(2500, 100, 0, 900), true);
    v.look[1] = -1; Is("turned round: the one behind", at(0, -2000, 300, 400), true); Is("turned round: the one ahead", at(0, 2000, 300, 400), false);
    v.known = false; Is("no camera", at(0, -9000, 0, 1), true);
    float a[3] = { 1000, 2000, 0 }, b[3] = { 1000.5f, 2000, 0 }, c[3] = { 1000, 2000, 77 };
    Is("same tree, same timing", SwayOffset(a) == SwayOffset(a), true);
    Is("neighbour, other timing", fabsf(SwayOffset(a) - SwayOffset(b)) > 0.5f, true);
    Is("height does not matter", SwayOffset(a) == SwayOffset(c), true);
    int bins[10] = { 0 };
    for (int i = 0; i < 1000; i++) { float p[3] = { i * 173.25f - 60000, i * 91.5f, 0 }; float o = SwayOffset(p); Is("in range", o >= 0 && o < 600, true); bins[(int)(o / 60)]++; }
    for (int i = 0; i < 10; i++) Is("spread over the loop", bins[i] > 50 && bins[i] < 160, true);
    printf("%s  gate: %d checks, %d wrong\n", bad ? "FAILED" : "OK", n, bad);
    return bad != 0;
}
