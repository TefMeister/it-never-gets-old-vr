// ngo_chems.cpp -- LEVER 20 (FO-031): PROTECTION FROM A CHEM, A DRINK, A PERK OR A REWARD MAKES EVERY HIT SMALLER.
//
// Since armor is extra health (lever 13), Damage Resistance and Damage Threshold read 0 for everybody, and nine things to
// eat and drink, Nerd Rage and a few rewards lost what they did with them. Tefa's yes, 2026-12-23, docs/chems-proposal.md:
//   - resistance: that many per cent off every hit;  threshold: that many points off every hit;
//   - before the armor, so the armor lasts longer too;
//   - all the per cents together take at most half of a hit, and a hit always does at least a fifth of itself.
// For people only (the player, companions, enemies): creatures and robots have their own rule (lever 15).
//
// Where the numbers come from: not from the actor's own "resistance now", which holds the worn armor's share too, but from
// the effects running on him, one by one: each says which value it moves and by how much. So a chem of a new mod counts by itself.
// Toughness, Stonewall and the like are not in this list: they have a step of their own in the hit maths, which still works.
// Step order in a hit: 1 the hit maths -> 2 OURS, first thing in lever 13's step -> 3 the armor takes what it can -> 4 health.
// Only while lever 13 (a) is on: otherwise the game still counts the two values itself, and they would count twice.
#include "ngo_shared.h"

// ---- settings table: the rule ----
static const float MOST_PER_CENT = 50.0f;           // all the per cents together
static const float LEAST_SHARE   = 0.20f;           // of the hit always gets through (the game's own floor)

// ---- settings table: the game (FalloutNV.exe 1.4.0.525) ----
static const int   AV_DAMAGE_RESIST = 18, AV_DAMAGE_THRESHOLD = 76;
static const DWORD ACTOR_EFFECTS = 0x94;            // the actor's "effects run on me" part
static const int   SLOT_EFFECT_LIST = 2;            // its function table's third entry: -> the running effects
struct EffectTable { DWORD table, listFn; const char* who; };
static const EffectTable EFFECT_TABLES[] = {
    { 0x010841BC, 0x008C4090, "actor" },
    { 0x010869D4, 0x008C4090, "character" },
    { 0x0108A9A4, 0x00939710, "player" },
};
static const DWORD VALUE_EFFECT_TABLE = 0x0107C68C; // the class of effect that moves an actor value
static const DWORD EFFECT_IN_FORCE = 0x10;          // its conditions hold right now
static const DWORD EFFECT_APPLIED  = 0x11;
static const DWORD EFFECT_ENDED_A  = 0x12, EFFECT_ENDED_B = 0x13;
static const DWORD EFFECT_SIZE     = 0x1C;          // below 0 = it takes away
static const DWORD EFFECT_KIND     = 0x2C;          // of the spell it came from:
static const int   KIND_ENCHANTMENT = 6;            // a worn or held thing's: that is the armor's side, not counted here
static const DWORD EFFECT_VALUE    = 0x48;          // which actor value it moves

struct EffectNode { char* effect; EffectNode* next; };
typedef EffectNode* (__fastcall* EffectList_t)(void* part);
static bool g_on;

bool ProtectionInstall()
{
    for (const EffectTable& t : EFFECT_TABLES) if (((DWORD*)t.table)[SLOT_EFFECT_LIST] != t.listFn) {
        Log("lever 20: OFF: the %s's list of running effects is not the game's own (0x%08X)", t.who, ((DWORD*)t.table)[SLOT_EFFECT_LIST]);
        return false;
    }
    g_on = true;
    Log("lever 20: on (chems, drinks, perks and rewards that protect: per cents, at most %.0f, and points come off a hit before the armor; at least %.0f %% of it stays)",
        MOST_PER_CENT, LEAST_SHARE * 100);
    return true;
}

// what is left of a hit; *why = what was taken off, "" = nothing
float AfterProtection(void* actor, float damage, const char** why)
{
    static char text[120];
    *why = "";
    if (!g_on || !(damage > 0) || IsCreature(actor)) return damage;
    void* part = (char*)actor + ACTOR_EFFECTS;
    float perCent = 0, points = 0;
    for (EffectNode* n = ((EffectList_t)(*(void***)part)[SLOT_EFFECT_LIST])(part); n; n = n->next) {
        char* e = n->effect;
        if (!e || *(DWORD*)e != VALUE_EFFECT_TABLE) continue;
        if (!e[EFFECT_APPLIED] || !e[EFFECT_IN_FORCE] || e[EFFECT_ENDED_A] || e[EFFECT_ENDED_B]) continue;
        if (*(int*)(e + EFFECT_KIND) == KIND_ENCHANTMENT) continue;
        int av = *(int*)(e + EFFECT_VALUE);
        if (av == AV_DAMAGE_RESIST) perCent += *(float*)(e + EFFECT_SIZE);
        else if (av == AV_DAMAGE_THRESHOLD) points += *(float*)(e + EFFECT_SIZE);
    }
    if (!(perCent > 0)) perCent = 0;                // what takes protection away can use up a chem, never make a hit bigger
    if (!(points > 0)) points = 0;
    if (perCent == 0 && points == 0) return damage;
    float off = perCent < MOST_PER_CENT ? perCent : MOST_PER_CENT;
    float left = damage * (1 - off / 100) - points, least = damage * LEAST_SHARE;
    if (left < least) left = least;
    sprintf_s(text, "%.0f %% and %.0f point(s) of protection: %.2f -> %.2f", perCent, points, damage, left);
    *why = text;
    return left;
}
