// ngo_shared.h -- what the core-rules add-on's source files share. One rule set, several files: the hand-written
// files stay under the size budget, and a rule that turns out wrong can be taken out whole.
#pragma once
#include <windows.h>

// ngo_core_rules.cpp
void  Log(const char* fmt, ...);
bool  Same(DWORD at, const BYTE* expect, int n, const char* what);   // "are these still the game's own bytes"
bool  Write(DWORD at, const void* bytes, int n);
void* Player();

// ngo_armor_pool.cpp (LEVER 13, FO-031: armor is extra health)
void ArmorPoolInstall();     // once, when the add-on loads
void ArmorPoolReset();       // a save was loaded or a new game started: what is remembered about actors is dropped
