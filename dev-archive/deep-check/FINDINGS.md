# Deep check: findings

One list, worst first: crash or lost save, wrong in play, slow, leftover. Written by `/dc`, which only reads: nothing
here was seen in a run unless its line says so. A line leaves the open list only as **fixed in build N**,
**cleared: why**, or **kept on purpose: whose words**. Owner: the game's next `/pd` or `/lm`.

CERTAIN = every step was read in the code. SUSPECTED = one step is not proven; the cheapest test that decides it is named.

**No fixing before the first game start:** rules 13 to 20 of the add-on (f701ca5f3558) were never started. That start comes
first (`/lm`), then the fixes: at most three a build, worst first.

## Open

### Crash or lost save

Nothing found in the files read.

### Wrong in play

- **DC-001 · CERTAIN · on the board as FO-051 (F-547) · most helmets protect nothing** `[inferred-static 2026-12-23]`, the count `[measured]`
  What the player would see: a combat helmet, a metal helmet, a riot helmet or an NCR trooper's helmet does nothing. A shot in
  the head goes straight to health, the helmet never wears, for the player and for every enemy. Only 45 of the 207 playable
  helmets and hats that can wear out work (power armor helmets and other pieces that cover the head or the hair).
  Tefa's decision was the opposite: *"helmets will be tough armor so headshots won't come easy"*.
  Where: `ngo_armor_pool.cpp` ArmorStep, the "worn piece" call (155). It asks the game's own function (0x0089D8B0), and for a
  head hit that one looks only at body slots 0 (head) and 1 (hair): 0x0089D8C8, 0x0089D8DB, then 0x004C8C10, then the slot
  test 0x00480AF0. The other 162 sit in the slots hat, headband, mask or glasses and none has a model list that would add
  the head. Rule 14 (`ngo_toughness.cpp`) gives those same pieces their big new condition (Combat Helmet 165, Reinforced
  Mk II 245, Metal Helmet Reinforced 280), so the numbers are there and never asked for.
  Trigger: every hit on body part 1 or 2 while one of those 162 is worn. No other add-on in the list changes the lookup (39
  files searched: Stewie Tweaks only calls it).
  How to prove: the next desk start, a combat helmet on somebody, one hit on the head: the log says `body part 1 ... nothing
  worn there`. A power armor helmet instead: `helmet A -> B`.
  Fix idea: ask "worn in this slot" (0x00891B90) ourselves for 0, 1, 10 (hat), 9 (headband), 14 (mask), and take the piece with
  the most condition left. Do DC-006 in the same step.

- **DC-002 · CERTAIN · on the board as FO-052 (F-548) · a save without its partner file is taken for a new game** `[inferred-static 2026-12-23]`
  What the player would see: a level 30 character loaded from a save that was copied or restored without its `.nvse` file gets
  29 SPECIAL points for nothing, can get the 3 start points a second time, and the starter kit again if the vault was left.
  Where: `ngo_core_rules.cpp` OnNewGame (651). xNVSE calls it for a real new game AND when a save's `.nvse` file is missing or
  reading it throws (its `HandleLoadGame`: "treat this as a new game"; the source of 6.4.9 was read, the version installed
  here). The file's own words promise the opposite ("an old save without it is taken as it stands").
  How to prove: a copy of a test save under a new name, without its `.nvse`; load it: `state: new game: level 1` in the log.
  Fix idea: at the first rule check after "new game", a level above 1 is treated like a save without our record.
  Our own save tools (`ingo_saves.py`, `save_rename.py`) copy both files, so they do not cause it.

- **DC-003 · CERTAIN · on the board as FO-053 (F-549) · armor no longer protects arms, legs and head from being crippled** `[inferred-static 2026-12-23]`
  What the player would see: whole armor on, no health lost, and still a crippled leg after a few hits, sooner than in the
  game as it ships.
  Where: rule 13 makes Damage Resistance and Threshold read 0. The limb share of a hit is worked out from what those two leave
  of it (0x009B5623 the armor maths, right after it 0x009B562D the limb step, 0x00647A30), and the pool only touches the
  health part (`ngo_armor_pool.cpp` 176). So the armor used to soften the limb share and now nothing does.
  In the notes so far: "limbs do not go through here" is named as a limit (`docs/core-rules.md` sections 19 and 24), "what limb
  damage does" was left "to decide later" (section 3), and that they got WEAKER was not seen. Robots' limbs are on purpose
  (`docs/toughness-proposal.md`: "only its health is protected").
  Fix: cut the limb share by the same part of the hit that the armor stopped. Decided (Tefa 2026-12-23: *"yes"*); the spot and two traps are in
  `docs/core-rules.md` section 25. Not written yet: waits for the first game start, then goes in one build with DC-001 and DC-006.

- **DC-004 · CERTAIN · on the board as FO-054 (F-550) · one Luck point too many in the count** `[measured 2026-12-23, the script]`
  What the player would see: every stat full one point early; or, with Luck already full, a point that does nothing.
  Where: the Lucky 8-Ball. `docs/core-rules.md` (the table of section 1) says "+1 while carried, an item, not a permanent
  point". In this list its script gives the ability when the ball is picked up and the line that takes it away is switched
  off, so the point stays for good. Rule 9's list (`WORLD` in `ngo_core_rules.cpp`) does not know it, and the exact sum of 70
  points is 71.
  Fix idea: our plugin gives the script its removal line back (then the notes are right), or the ball joins the world list and
  one point goes elsewhere.

- **DC-005 · SUSPECTED · low · a level that goes down** `[inferred-static 2026-12-23]`
  What the player would see: after going back to level 1, the levels earned again bring no SPECIAL point.
  Where: `RuleCheck` only looks at a level that is higher than the last one seen. The one script that lowers it is the
  Goodsprings "change your character" step (level 1, all stats 5, and 35 points by our count). Its quest is not started at the
  beginning and Doc Mitchell's quest starts it only when Vault 101 was NOT played, so a normal game cannot reach it.
  Not proven: a start of this list that skips Vault 101. Test: none needed as long as there is no such start.

### Slow, or getting in the way of a test

- **DC-006 · CERTAIN · each hit leaves a crumb of memory behind** `[inferred-static 2026-12-23]`
  What the player would see: nothing for hours; about 1 MB after some twenty thousand hits (a guess from the sizes).
  Where: `ngo_armor_pool.cpp` ArmorStep. The "worn piece" call makes a NEW small record each time (0x004C8C10), and the game
  deletes it after use (0x0089D34B calls 0x004459E0 with 1). We never do.
  Fix idea: the same delete call at the end of our step, for every record asked for. Together with DC-001.

- **DC-007 · CERTAIN · on the board as FO-055 (F-551) · the log silently loses lines while somebody reads it** `[measured 2026-12-23]`
  What it does: the whole next desk start is judged by `ngo_core_rules.log`. Its writer opens the file for itself alone, so
  while another program has it open the line is lost and nothing says so (a small program with the shipped code: nobody
  reading = written, a reader open = LOST, reader gone = written again).
  Where: `Log()` in `ngo_core_rules.cpp`, `fopen_s`. Until it is fixed: read the log in short looks, never keep it open.
  Fix idea: `_fsopen` with "others may read and write".

- **DC-008 · CERTAIN · low · log lines stop after 40 per kind** `[inferred-static 2026-12-23]`
  `Few()` counts for as long as the program runs, not per loaded save. About 20 level-ups or a few reloads into a long run the
  lines of rules 2 and 10 stop, and a tester would read that as "the rule stopped". The log also grows for ever. Fix idea:
  count again after each load, and say once "no more lines of this kind".

### Leftover, or words that no longer fit

- **DC-009 · CERTAIN · leftovers** `[measured 2026-12-23]`
  - `ngo_core_rules.cpp`, the head: "everything here is compile-verified only"; rules 1 to 12 were seen working on 2026-12-22.
  - `ngo_armor_pool.cpp` 30: "the numbers are proposals until Tefa sets them"; they are set (`docs/core-rules.md` section 20).
  - `ngo_shared.h`: "what is remembered about actors is dropped"; `ArmorPoolReset` only starts the log count again.
  - `build_plugin.py`: the `PERK_RANKS` step has an empty list.
  - `test/build_test.bat`: switches on two switches that are on already.
  - `ngo_starter_kit.cpp` 68: a number printed with the wrong sign mark (harmless, the compiler's C4777).

## Closed

Nothing yet: this is the first run.

## Looked at and cleared (so nobody looks twice)

- **The start screens:** all four commands (baby book and Vigor Tester, each with and without a number) end in the two functions
  we take. That we never read their number is harmless: the script runner steps on by the length of the line.
- **The birth scene, the G.O.A.T., the vault door, Doc Mitchell** do not wait for a screen we swallow: the birth quest has its own
  10-second timer, the G.O.A.T. lines set their stages themselves, the door's two buttons just ask again.
- **The G.O.A.T. sets tag skills directly, without the screen** (`setPlayerTagSkill`): worth nothing, the tag bonus is 0. At most
  a mark in the Pip-Boy.
- **Two perk picks in one level-up:** the game's click asks "is it marked" first (0x00785AD9), so a second click takes the mark
  off; our "make room" runs only for a new mark. The test clicks the same way.
- **More skill points than room at level 50:** the sum is 1,300 on both sides and a full skill's book waits, so the last level-up
  always has room.
- **A broken piece:** the game takes only broken WEAPONS out of the hands, so the piece we read after the hit is still there.
- **Two threads:** a hit found on a helper thread is handed to the main thread at the top of `HitMe`, so our step runs on one.
- **Armor in saves from before rule 14** keeps its old number of points under a new, mostly bigger maximum: it looks more worn than
  it was. Only old test saves; a new game never sees it.
- **Lasting stat bonuses:** all 38 abilities in the list that move a stat were looked at. The ones for good are in rule 9's list
  except the 8-Ball (DC-004); the rest come and go by themselves or belong to traits that are off the list.
- **Cost per frame:** the rules are checked every 20th pass; nothing searches by name or reads a file while playing.
