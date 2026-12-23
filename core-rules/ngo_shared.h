// ngo_shared.h -- what the core-rules add-on's source files share. One rule set, several files: the hand-written
// files stay under the size budget, and a rule that turns out wrong can be taken out whole.
#pragma once
#include <windows.h>
#include <stdio.h>

// ngo_core_rules.cpp
void  Log(const char* fmt, ...);
bool  Same(DWORD at, const BYTE* expect, int n, const char* what);   // "are these still the game's own bytes"
bool  Write(DWORD at, const void* bytes, int n);
void* Player();
int   Level();                                                       // the player's level
void* FormById(DWORD id);                                            // a loaded record of FalloutNV.esm (its ids are whole), 0 = none
bool  FromFile(void* form, const char* name);                        // was this record first made by that file
void  Say(const char* line);                                         // one line of the game's console, silently
struct MoreState { UINT32 educatedGiven, perkPicksWaiting, kit; };   // per save, from record version 3 on (0 = nothing yet)
MoreState& More();
DWORD RepointCall(DWORD site, DWORD expect, void* to, const char* what);   // a CALL goes to us -> its old target, 0 = left alone

// ngo_armor_pool.cpp (LEVER 13, FO-031: armor is extra health)
void ArmorPoolInstall();     // once, when the add-on loads
float TrueValue(void* actor, int av);     // an actor value as the game itself would say it, past our "DR and DT read 0"
bool  IsCreature(void* actor);            // creatures and robots; false for the player and every person

// ngo_toughness.cpp (LEVER 14, FO-046: every armor its own max condition; LEVER 15, FO-048: creatures and robots)
void  ArmorConditions();     // once, after the data is loaded
float DamageShare(void* actor, void* hit, const char** why);

// ngo_perk_page.cpp (LEVERS 16 to 18, FO-029 FO-050 FO-040: the screen can always be left, picks wait, Educated)
void PerkPageInstall();      // once, when the add-on loads
int  LevelUpExtraPoints();   // a level-up screen is being made -> skill points on top of the 6

// ngo_starter_kit.cpp (LEVER 19, FO-035: one kit for everyone, once, on leaving Vault 101)
void StarterKitInstall();    // once, when the add-on loads
void StarterKitLoaded(bool recordKnowsIt);     // a save was loaded (false: its record is older than the kit) or a new game started (true)
void StarterKitCheck(bool menuOpen);           // at every rule check

// ngo_chems.cpp (LEVER 20, FO-031: chems, drinks, perks and rewards that protect make every hit smaller)
bool  ProtectionInstall();   // once, when the add-on loads, and only with lever 13 (a) on
float AfterProtection(void* actor, float damage, const char** why);

// ngo_armor_pool.cpp again
void ArmorPoolReset();       // a save was loaded or a new game started: what is remembered about actors is dropped
