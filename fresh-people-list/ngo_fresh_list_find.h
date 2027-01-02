// ngo_fresh_list_find.h -- finds TTWVR's picture counter for its list of nearby people. No Windows types, so test/find_test.cpp can try it alone.
#pragma once
#include <string.h>

// TTWVR 1.3.2h3 at +0x34C021. -1 = any byte (an address, which moves when Windows loads the DLL somewhere else).
//   mov edi,[counter]; counter / 6 ...; counter = edi + 1; not a sixth picture? skip; else make the list: reach 2000, at most 24
static const short LIST_CODE[] = {
    0x8B, 0x3D, -1, -1, -1, -1, 0xB8, 0xAB, 0xAA, 0xAA, 0xAA, 0x8B, 0xCF, 0xF7, 0xE7, 0x47, 0xC1, 0xEA, 0x02, 0x89, 0x3D, -1, -1, -1, -1,
    0x8D, 0x04, 0x52, 0x03, 0xC0, 0x2B, 0xC8, 0x75, -1, 0x51, 0xC7, 0x04, 0x24, 0x00, 0x00, 0xFA, 0x44, 0x6A, 0x01, 0x6A, 0x18, 0x68 };
enum { LIST_CODE_SIZE = sizeof LIST_CODE / sizeof LIST_CODE[0], COUNTER_READ = 2, COUNTER_WRITTEN = 21 };

// How often the code stands in `code`; `at` = the counter's address as the code names it (0 when not found exactly once, or when
// the address read and the address written are not the same one).
inline int FindCounter(const unsigned char* code, size_t size, unsigned* at)
{
    int found = 0; *at = 0;
    for (size_t i = 0; i + LIST_CODE_SIZE <= size; i++) {
        int k = 0;
        while (k < LIST_CODE_SIZE && (LIST_CODE[k] < 0 || code[i + k] == (unsigned char)LIST_CODE[k])) k++;
        if (k < LIST_CODE_SIZE) continue;
        unsigned r, w; memcpy(&r, code + i + COUNTER_READ, 4); memcpy(&w, code + i + COUNTER_WRITTEN, 4);
        found++; *at = r == w ? r : 0;
    }
    if (found != 1) *at = 0;
    return found;
}
