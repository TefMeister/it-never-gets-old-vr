// find_test.cpp <TTWVR.dll> <1 = the counter must be found, 0 = it must not> ... -- the search of ngo_fresh_list, tried on the real files.
#include <stdio.h>
#include <stdlib.h>
#include <vector>
#include "../ngo_fresh_list_find.h"
int main(int n, char** v)
{
    int bad = 0;
    for (int i = 1; i + 1 < n; i += 2) {
        FILE* f = fopen(v[i], "rb"); if (!f) { printf("BAD  cannot open file %d\n", i); return 1; }
        std::vector<unsigned char> d; unsigned char b[65536]; size_t g; while ((g = fread(b, 1, sizeof b, f)) > 0) d.insert(d.end(), b, b + g); fclose(f);
        unsigned at; int c = FindCounter(d.data(), d.size(), &at); bool want = atoi(v[i + 1]) != 0, ok = want ? c == 1 && at : c == 0 && !at; bad += !ok;
        printf("%s file %d: the code stands there %d time(s), counter %08X\n", ok ? "ok  " : "BAD ", (i + 1) / 2, c, at);
    }
    printf(bad ? "%d BAD\n" : "all good\n", bad); return bad;
}
