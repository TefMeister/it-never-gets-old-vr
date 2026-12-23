# 2026-12-23 (early afternoon, /pd, Opus): every perk against a start from 0, a level-up screen without a way out, the traits and kit proposal

The game was not started; nothing here has been seen running. All detail: `docs/core-rules.md` sections 21 and 22; `docs/traits-and-kit-proposal.md`.

- **All 146 perks can be reached** from 0 `[verified-numerically 2026-12-23]`: `tools/core_rules/perk_reach.py pick`.
- **A trap found and fixed:** at level 5 many characters have no perk to take, and the screen only closes after a pick `[inferred-static]`. Rule 16
  (`core-rules/ngo_perk_page.cpp`) opens it `[compile-verified]`; its shipped code passes 9 of 9 cases outside the game.
- **The proposal** for the eight traits, Logan's Loophole, Educated, Tag!, the starter kit and the four bonus packs is written; nothing of it is built.
- **The repair screen's addresses hold in our program** `[measured]`; the formula has two callers, both in that screen, so merchants are out of it.

What is NOT established: that a player really gets stuck (nobody has stood in that screen), and that setting the picks to 0 lights "Done". The line
`lever 16: level 5: none of the ...` with a dead Done would mean the number is read from somewhere else; no line at all with nothing to pick would mean
our question ("can it be taken") differs from the one the list is greyed with. Also open: whether rule 6 banks the points of Impartial Mediation and
Broad Daylight.

**Lesson:** "it is on the list of things to look at one day" hid a dead end in the first hour of play. A rule that changes the start gets its
read-through of the first ten levels in the same session.
