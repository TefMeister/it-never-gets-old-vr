# 2026-12-23 (midday, /pd, Opus): toughness rules on, plasma grenades, 32 books per skill, the chem proposal

The game was not started; nothing here has been seen running. All detail: `docs/core-rules.md` section 20; `docs/chems-proposal.md`.

- **Rules 14 and 15 are on** with Tefa's agreed numbers; 664 armors and 84 kinds of hit compared with the sums worked out
  apart: no difference `[verified-numerically 2026-12-23]`.
- **Plasma grenades are energy weapons against robots.** Not by name: the weapon says which value resists its damage (+0x16C), and
  the game's own hit maths reads the same field `[measured]`. By the same mark plasma mines and the stun grenade count too
  (Tefa was asked about grenades only: told). Pulse says EMP and stays normal.
- **32 books for every skill on all eight routes** `[verified-numerically]`, 16 records in our plugin, no new object placed.
- **The chem proposal is written**, nothing built.

What is NOT established: that an explosion's hit record carries the grenade's weapon in the running game (`[inferred-static]`,
0x009B57D7 stores it). If a plasma grenade's line says `robot, normal weapon`, that is the thing to look at, not the numbers.

**Lessons**
- My first book count said 33 nearly everywhere: `TestQABooks`, a testers' box with one of every book in a room without a door,
  was counted. The older tally skipped it by its name. Now left out by name with the reason beside it, and the old plugin run through
  the same counter gives the hand count exactly: that is the check that the counter is right.
- The record reader loaded gigabytes to read a header, and searched owners without its index. Now it maps the files and uses the
  index: the plugin build went from 6 s to 0.3 s with a byte-identical result.
