# The same number of skill books for every skill: the per-skill table and the cheapest number (32)

From: the background reader of the 2026-12-22 live session. For: the modding lane (FO-030; `docs/core-rules.md`
sections 9 and 12, line 4 of "everything that needs changing later").

**Where the numbers come from:** every count below is taken from the corrected table of
`modding-notes/2026-12-22-reader-skill-book-reachability.md` (plugin data only, `[inferred-static]`). Nothing was
recounted from the plugins in this run and nothing was seen in the game. What is new here is only arithmetic on
that table (`[measured]` in the sense of "added up"), and a proposal (`[hypothesis]` until Tefa picks).

## The table

"Counted" = the note's table (418 in all). "Sure on any route" = the same minus the six copies that depend on a
route or on something not yet looked at in the game.

| Skill | Counted, Megaton house | Counted, Tenpenny suite | Route-dependent copies inside that number | Sure on any route, Megaton | Sure on any route, Tenpenny |
| --- | --- | --- | --- | --- | --- |
| Barter | 32 | 32 | 2: overpass camp (probably never appears in TTW), Tenpenny "attack" copy (violent route only) | 30 | 30 |
| Energy Weapons | 32 | 31 | - | 32 | 31 |
| Explosives | 32 | 32 | - | 32 | 32 |
| Guns | 32 | 32 | - | 32 | 32 |
| Lockpick | 32 | 32 | - | 32 | 32 |
| Medicine | 32 | 32 | - | 32 | 32 |
| Melee Weapons | 32 | 32 | 2: overpass camp, Derek Pacion's Grognak (a child who cannot be killed) | 30 | 30 |
| Repair | 32 | 32 | - | 32 | 32 |
| Science | 33 | 34 | 1: Ignacio Rivas (one HELIOS One choice only) | 32 | 33 |
| Sneak | 34 | 34 | - | 34 | 34 |
| Speech | 32 | 32 | 1: Tenpenny "attack" copy | 31 | 31 |
| Survival | 31 | 31 | - | 31 | 31 |
| Unarmed | 32 | 32 | - | 32 | 32 |
| **All** | **418** | **418** | **6** | **412** | **412** |

Two notes on the source:
- The earlier note says "5 doubtful copies: 413". Its own table lists six (it left Ignacio's Science book out of
  that sum). With all six out it is **412**.
- Not in any column: the four Honest Hearts crates (random, 0 to 16 books, about 1 on average, seven skills only).
  They have to be fixed whatever number is picked, or "the same for every skill" is luck again.

## Which number costs the fewest copies

Cost = how many copies have to be added or removed in total so every skill lands on the number.

| Target per skill | Counted, Megaton | Counted, Tenpenny | Sure, Megaton | Sure, Tenpenny |
| --- | --- | --- | --- | --- |
| 30 | 28 | 28 | 22 | 22 |
| 31 | 15 | 15 | 13 | 13 |
| **32** | **4** | **6** | **8** | **10** |
| 33 | 13 | 15 | 19 | 19 |

**32 is the cheapest in every way of counting** (13 x 32 = 416 books in the world). Ten of the thirteen skills
already stand on 32.

What the 32 needs, in copies:
- **By the counted numbers (Megaton):** Science -1, Sneak -2, Survival +1. Four copies. With the Tenpenny suite:
  also Energy Weapons +1 and one more Science -1.
- **By the sure numbers (Megaton):** Barter +2, Melee Weapons +2, Speech +1, Survival +1, Sneak -2. Eight copies.

## A proposal that makes it 32 on every route with about 11 small plugin edits `[hypothesis]`

Instead of adding fresh copies and leaving the route-dependent ones lying about (a player on that route would
then end at 33 or 34), turn each route-dependent copy into a sure one:

| # | Edit | Effect |
| --- | --- | --- |
| 1 | Tenpenny suite's Science-theme book becomes an Energy Weapons book (as in the Megaton house) | both homes give the same: Energy Weapons 32, Science 33 (32 sure + Ignacio's) whichever home |
| 2 | One Sneak copy becomes a Survival book | Sneak 33, Survival 32 |
| 3 | One Sneak copy removed | Sneak 32 |
| 4 | Ignacio no longer hands out his Science book (or: he hands it out on every outcome and one other Science copy goes) | Science 32 on every route |
| 5 | The overpass camp's circle undone (TTW's extra enable parent on the trigger taken off again) | Barter and Melee Weapons each +1 sure, for everyone who finishes the two quests |
| 6, 7 | Tenpenny "attack" Barter copy removed; one Barter book placed somewhere always reachable | Barter 32 on every route |
| 8, 9 | Tenpenny "attack" Speech copy removed; one Speech book placed somewhere always reachable | Speech 32 on every route |
| 10, 11 | Derek Pacion's Grognak taken out of his pockets and placed beside him (not needed if a look in the game shows he can be pickpocketed) | Melee Weapons 32 without stealing from a child |
| 12 | The Honest Hearts crate list loses its two book entries | no random extras |

Result: 32 for each of the 13 skills, 416 in all, the same with either home and on every quest route.
With books worth 2 points (Comprehension) that is 832 skill points from books instead of the 836 the sums in
`docs/core-rules.md` section 9 use: 4 fewer, to go into the "last few points" there.

## What still needs a look in the game before this is built (from the earlier note, unchanged)

1. The overpass camp: does it appear in TTW at all? (decides whether edit 5 is needed or whether those two are
   already there)
2. Derek Pacion: can he be pickpocketed? (decides edits 10 and 11)
3. Which Sneak copies to change: pick two that are easy to find, so nothing hard-won disappears. Not chosen here.

Still missable though counted (a player can walk past them, the world total stays 32): the birthday Grognak in
Vault 101, the Vault 101 Barter book (two chances), Sinclair's bag in the Sierra Madre vault, the X-13 Sneak book
(first optional completion only), the two Wasteland Survival Guide bonus books, Tulip's Speech book (while she
lives).
