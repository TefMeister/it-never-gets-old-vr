// ngo_sway_gate.h -- which swaying tree moves this frame. No game types here, so test/gate_test.cpp can try it alone.
#pragma once
#include <math.h>
#include <string.h>

struct SwayView { float eye[3]; float look[3]; bool known; };          // where the camera is and which way it looks
struct SwayRange { float nearBy, farthest, cone; };                    // units, units, cosine of the half angle

// A tree moves when it is close enough to notice AND inside a generous cone in front of the eyes. Close by it always
// moves: a crown overhead is in view while its middle is not. No camera known = move it (never a dead forest by mistake).
inline bool SwayWanted(const float centre[3], float radius, const SwayView& v, const SwayRange& r)
{
    if (!v.known) return true;
    float d[3], dist2 = 0;
    for (int i = 0; i < 3; i++) { d[i] = centre[i] - v.eye[i]; dist2 += d[i] * d[i]; }
    float dist = sqrtf(dist2), gap = dist - radius;
    if (gap > r.farthest) return false;
    if (gap < r.nearBy) return true;
    float ahead = d[0] * v.look[0] + d[1] * v.look[1] + d[2] * v.look[2];
    return ahead + radius >= r.cone * dist;
}

// No more than so many trees at once: with more than that moving, the reach shrinks a little every picture, so the nearest
// ones keep moving; with clearly fewer it grows back. Between the two it rests, so trees at the edge do not flicker.
inline float SwayReach(float reach, int moved, int most, const SwayRange& r)
{
    if (moved > most) reach *= 0.98f;
    else if (moved * 10 < most * 7) reach *= 1.01f;
    return reach < r.nearBy ? r.nearBy : reach > r.farthest ? r.farthest : reach;
}

// The little table that remembers what each tree shows: a place per tree, by its address.
const unsigned SWAY_SLOTS = 4096, SWAY_AGAIN = 16;                     // places; set again every so many pictures
inline unsigned SwaySlot(unsigned address) { return ((address >> 4) * 2654435761u) >> 20; }

// Every copy of a tree gets its own place in the loop, from where it stands: the same after every load.
inline float SwayOffset(const float at[3])
{
    unsigned h = 2166136261u;
    for (int i = 0; i < 2; i++) {
        unsigned bits; memcpy(&bits, &at[i], 4);
        for (int k = 0; k < 4; k++) h = (h ^ ((bits >> (8 * k)) & 255u)) * 16777619u;
    }
    h ^= h >> 15;
    return (h % 60000u) / 100.0f;           // 0 to 600 seconds
}
