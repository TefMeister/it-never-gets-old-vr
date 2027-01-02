// ngo_fast_cores_pick.h -- which cores the game's own thread may use. No Windows types here, so test/pick_test.cpp can try it alone.
#pragma once

struct Core { unsigned long id; unsigned char speed; };                // a processor's core half as Windows names it; higher speed class = faster

// Are some of this processor's cores slower than others?
inline bool SomeAreSlow(const Core* all, int n)
{
    for (int i = 1; i < n; i++) if (all[i].speed != all[0].speed) return true;
    return false;
}

// The thread was told to use `chosen`. When one of those is a slow core: write every fast one to `fast` and give their number.
// 0 = leave it as it is (nobody chose for it, all cores alike, or only fast ones chosen).
inline int FastInstead(const Core* all, int n, const unsigned long* chosen, int m, unsigned long* fast)
{
    if (m <= 0 || !SomeAreSlow(all, n)) return 0;
    unsigned char best = 0; bool slow = false; int out = 0;
    for (int i = 0; i < n; i++) if (all[i].speed > best) best = all[i].speed;
    for (int i = 0; i < n; i++) for (int k = 0; k < m; k++) if (all[i].id == chosen[k] && all[i].speed != best) slow = true;
    if (!slow) return 0;
    for (int i = 0; i < n; i++) if (all[i].speed == best) fast[out++] = all[i].id;
    return out;
}
