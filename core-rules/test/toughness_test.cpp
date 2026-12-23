// toughness_test.cpp -- runs the SHIPPED ngo_toughness.cpp against a made-up record list, no game needed (FO-046, FO-048).
// Input: lines "dt dr slots kind condition" (from tools/core_rules/toughness_table.py test). Output: the new condition
// per line, then the damage shares. The python side works the same numbers out on its own and compares.
#include <cstdarg>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include "ngo_toughness_on.cpp"     // the shipped file with its two switches turned on by the test's build step
void Log(const char* f, ...) { va_list a; va_start(a, f); vfprintf(stderr, f, a); va_end(a); fputc('\n', stderr); }
static float g_dt; static bool g_creature;
float TrueValue(void*, int av) { return av == 76 ? g_dt : -1.0f; }
bool  IsCreature(void*) { return g_creature; }

int main(int argc, char** argv)
{
    // the game keeps its record list at a fixed address: give this test the same address
    if (!VirtualAlloc((void*)(FORM_MAP & ~0xFFFF), 0x10000, MEM_RESERVE | MEM_COMMIT, PAGE_READWRITE)) { fprintf(stderr, "no room at the address\n"); return 2; }
    const DWORD CHAINS = 37;
    static DWORD map[4]; static void** table[CHAINS]; std::vector<char*> forms;
    map[1] = CHAINS; map[2] = (DWORD)table; *(DWORD**)FORM_MAP = map;
    FILE* f = fopen(argv[1], "r"); float dt, dr; unsigned slots, kind; int now, n = 0;
    while (fscanf(f, "%f %f %u %u %d", &dt, &dr, &slots, &kind, &now) == 5) {
        char* a = (char*)calloc(1, 0x190); void** link = (void**)calloc(3, 4);
        *(BYTE*)(a + 4) = 0x18; *(DWORD*)(a + 0x68) = 0x0102A59C; *(int*)(a + 0x6C) = now; *(DWORD*)(a + 0x74) = slots;
        *(BYTE*)(a + 0x78) = (BYTE)kind; *(short*)(a + 0x178) = (short)(dr * 100 + 0.5f); *(float*)(a + 0x17C) = dt;
        link[2] = a; link[0] = table[n % CHAINS]; table[n % CHAINS] = link; forms.push_back(a); n++;
    }
    char* other = (char*)calloc(1, 0x190); other[4] = 0x28; *(int*)(other + 0x6C) = 777;       // a weapon in the list: must stay as it is
    void** link = (void**)calloc(3, 4); link[2] = other; link[0] = table[0]; table[0] = link;
    ArmorConditions();
    for (char* a : forms) printf("A %d\n", *(int*)(a + 0x6C));
    printf("W %d\n", *(int*)(other + 0x6C));
    static char actor[0x200], base[0x200], hit[0x80], weapon[0x200]; *(char**)(actor + 0x20) = base;
    const char* why;
    // what the hit came from, {skill, resisted by}: 0 no weapon, 1 gun, 2 energy weapon, 3 frag, 4 plasma, 5 pulse grenade, 6 a gun whose damage is energy
    static const int KIND[7][2] = { {0, 0}, {41, -1}, {34, -1}, {35, -1}, {35, 60}, {35, 61}, {41, 60} };
    for (int creature = 0; creature < 2; creature++) for (int robot = 0; robot < 2; robot++) for (int w = 0; w < 7; w++) for (int d = 0; d <= 30; d += 15) {
        g_creature = creature != 0; g_dt = (float)d; base[0x12C] = robot ? 6 : 1;
        *(char**)(hit + 0x30) = w ? weapon : nullptr; *(int*)(weapon + 0x15C) = KIND[w][0]; *(int*)(weapon + 0x16C) = KIND[w][1];
        printf("S %d %d %d %d %.6f\n", creature, robot, w, d, DamageShare(actor, hit, &why));
    }
    return 0;
}
