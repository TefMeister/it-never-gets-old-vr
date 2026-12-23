# How tough should armor, creatures and robots be? The proposal (FO-046, FO-048)

**AGREED 2026-12-23: Tefa said yes to every number here, to turrets counting as robots, and to plasma grenades counting as
energy weapons.** Written the same day. **Both rules are SWITCHED ON since 2026-12-23, plasma grenades included, installed in
the test profile, no game started yet.** Every armor and creature by name: `toughness-proposal-lists.md`.

One point of an armor's condition stops one point of damage (rule 13), so the numbers below are simply "how much
damage it takes before it is gone".

## Armor (FO-046)

| Armor | Today | Proposed | | Helmet | Today | Proposed |
| --- | --- | --- | --- | --- | --- | --- |
| Raider armor | 100 | 125 | | Cowboy hat | 15 | 25 |
| Leather armor | 150 | 170 | | Combat helmet | 50 | 125 to 165 |
| NCR trooper armor | 400 | 285 | | Recon helmet | 40 | 180 |
| Metal armor | 100 | 295 | | Metal helmet | 50 | 205 |
| Combat armor | 400 | 340 | | Combat helmet, reinforced Mk II | 100 | 245 |
| Combat armor, reinforced Mk II | 650 | 495 | | T-45d power helmet | 75 | 640 |
| T-45d power armor | 1000 | 960 | | | | |
| T-51b power armor | 2000 | 1480 | | | | |

- How it is worked out: from the protection numbers the armor already has (15 per point of its Damage Threshold + 4 per
  point of its Damage Resistance; helmets 40 and 25; power armor twice that). An armor that is sturdier today keeps
  half of its lead, never more than double the sum: so the special and named armors stay better than the plain ones.
- A headshot does about double damage: a hunting rifle headshot is about 100, so a combat helmet stops one, a metal
  helmet nearly two, a power helmet six.
- **A fault this removes:** eleven armors and helmets have a condition of 99,915 to 100,000,000, the makers' "this never
  breaks" trick (the Anchorage simulation's armor, Raul's jumpsuit). With armor as extra health, wearing one would mean never being hurt.
  Two of them, the Winterized Combat Armor and its helmet, can be worn by the player outside the simulation too
  `[measured 2026-12-23, the plugin files]`.

## Creatures and robots (FO-048)

Shots to kill, body hits, gun skill and critical hits left out `[verified-numerically 2026-12-23]`; "today" is the game
as shipped, with its Damage Threshold.

| | Hunting rifle today | Proposed | Laser rifle today | Proposed |
| --- | --- | --- | --- | --- |
| Feral ghoul | 1 | 1 | 2 | 2 |
| Cazador | 4 | 6 | 8 | 12 |
| Giant radscorpion | 5 | 7 | 19 | 14 |
| Super mutant brute | 7 | 11 | 18 | 21 |
| Deathclaw | 14 | 22 | 46 | 44 |
| Protectron | 2 | 21 | 5 | 5 |
| Mister Gutsy | 3 | 33 | 15 | 7 |
| Securitron | 4 | 47 | 20 | 10 |
| Sentry bot | 9 | 110 | 38 | 22 |

- Creatures: 1.5 times as hard to kill, plus a bit more for the ones that had a hide of their own (deathclaw 2.25 times).
- Robots: ten times as hard again with anything that is not an energy weapon. Turrets are robots in the game's own list,
  so they follow the same rule (agreed).
- "Energy weapon" = the weapon uses the Energy Weapons skill (204 weapons), or it is an explosive whose own damage is energy:
  plasma grenades, plasma mines and the stun grenade. The game marks that on the weapon itself, so a new mod's plasma grenade
  follows by itself. Pulse grenades and mines are marked "EMP" and stay normal weapons. The pulse grenade's special harm to robots is an effect of its
  own and should keep working `[inferred-static]`.
- Shooting a robot's legs or antenna still cripples it as before: only its health is protected.
- Robot companions such as ED-E get the same protection. Rex counts as an animal in the game's own list.

## How it is built

Both are done in the running game, not by copying 600 records into our plugin: an update of TTW, or armor and creatures
from a new mod, follow the same rule by themselves. Nothing of anybody's is edited. Code: `core-rules/ngo_toughness.cpp`
(every number is in its settings table; the two switches are `ARMOR_CONDITION_ON` and `CREATURES_ON`). Checked without the
game: `core-rules/test/` runs the real compiled code over all 664 armors and 84 kinds of hit and compares it with
sums worked out separately (`python tools/core_rules/toughness_table.py test`): no difference.
