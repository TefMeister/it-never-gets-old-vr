# 2026-12-22 (afternoon, later): the core rules' first desk start, and EVP's link, in the running game

Session: /lm on the Build PC, Fable, Tefa away (his "11 yes" for the start; he asked for it to begin after the
Darkness and Ashes windows). Profile `TTW VR - MCP` only, on the OpenXR Simulator with VR Bench on, driven through the
fnv connector (console lines, the menus' own click handlers). Our two mods were ticked in that profile only (the
plugin last, place 1C); the play profile `TTW VR` is untouched. Both add-ons and the plugin were rebuilt from source
first (the plugin came out byte-identical to the installed one).

Run 1: the test save (Capital Wasteland, level 2), about 10 minutes. Run 2: a new game, about 5 minutes. Run 3: the
same save with our two mods unticked, for one "before" reading. Nothing was saved in the game. God mode was on for
most of run 1 (off for the Nerd Rage reading); every stat written from the console is listed below.

## The eight checks of `docs/core-rules.md` section 11

| # | Check | Result |
| --- | --- | --- |
| 1 | every rule "on", no "LEFT ALONE" | ✅ all seven on `[verified-live 2026-12-22, n=2 starts]` |
| 2 | rule 1, SPECIAL 0 really counts | ✅ Strength 1 -> 0: carry weight 160 -> 150; Endurance 1 -> 0: health 125 -> 105; the permanent value reads 0 `[verified-live, n=1]` |
| 3 | rule 4, the baby book does not open, stats 0 | ❌ then ✅ after a fix (below). New character: 5 5 5 5 5 5 5 -> 0 0 0 0 0 0 0, no screen `[verified-live, n=1]`. Whether the start quest carries on past the book: NOT seen (the opening film blocked the run, see below) |
| 4 | rule 3, no tag screen, 3 SPECIAL points instead | ✅ `SetTagSkills 3` on the new character: no screen, log "3 SPECIAL points wait instead" `[verified-live, n=1]`; the offer itself: see "Run 2" |
| 5 | rules 2 and 5, level-up: 6 skill points, then one SPECIAL point | ✅ the game's sum 11 -> 6 (three level-ups), Science 8 -> 14 on the screen, Continue closed it; then the game's own SPECIAL screen opened with the waiting points ("Distribute 3 Points") `[verified-live, n=1]`. The "any menu open" test does mean any menu: the points waited while the level-up screen was up |
| 6 | rule 6, the ceiling and the bank | ✅ Perception 2, Lockpick 6 + 30: stops at 20, 16 banked; Perception 3: 30, 6 banked; Perception 5: 36, bank 0. Strength and Endurance 0 pulled Melee, Unarmed and Survival to 0 with their points banked `[verified-live, n=1]` |
| 7 | rule 7, a book at a full skill waits | ✅ Lockpick 30 at ceiling 30: the book stays (2 in the bag), skill 30; with room: taught, 36 -> 37, one book gone. So a book gives 1 `[verified-live, n=1 each]` |
| 8 | NPCs do not get weaker | see "NPC skills" below |

## Found and fixed: rule 4 never ran (the command table)

`ShowSPECIALBookMenu` typed in run 1 OPENED the baby book although the log said "command slot is ours now". Cause:
xNVSE runs every script command from its own copy of the command table, made before add-ons load, so a slot changed in
the game's table is dead data `[hypothesis]`; that the slot swap had no effect is seen `[verified-live 2026-12-22, n=1]`.
Fix: `EntryJump` in `ngo_core_rules.cpp` writes a jump at the first bytes of the two commands themselves
(0x005CEFE0, 0x005CF5E0, both begin `55 8B EC 51 83`; the command never has to run again, so nothing is kept).
`check_addon_sites.py` checks those bytes too (17 checks, all as expected). After the fix, run 2: the screen does not
open and the stats go to 0. For the engine library: *on xNVSE, never take a vanilla command through the game's command
table; hook the command's own code.*

## Found, not fixed

- **The SPECIAL point screen shows a stat of 0 as 1** (`CharGenMenu`, both from rule 5 and from `AddSPECIALPoints`):
  Strength 0, Endurance 0, Luck 0 all read "1" on the list. What it WRITES is right: 3 points into Luck 0 gave Luck 3,
  and the untouched 0 stats stayed 0 `[verified-live, n=1]`. So it is the picture only; the Pip-Boy's SPECIAL page was
  not looked at. Board fault.
- **A SPECIAL screen closed without "Done" loses its points** (closed by the connector's force-close, not something a
  player can do with the buttons; rule 5 counts the points as offered when it opens the screen). To make safe: count
  them as given only when the stats have risen. Noted in section 13, no board row of its own (part of FO-034).
- **Level-ups queue**: `rewardxp 2000` at level 2 gave three level-ups in a row; each got 6 points and one SPECIAL
  point; the SPECIAL screen came once, after the last level-up screen, with all three points. As designed.

## NPC skills (check 8)

With our plugin in, a level 1 Raider near the save (ref 0605235B) reads Guns, Melee Weapons, Unarmed, Explosives and
Sneak all **0** (Strength 6, Perception 5, Agility 7, Luck 5, health 65) `[verified-live, n=1]`. Setting
`fAVDSkillPrimaryBonusMult` back to 2 in the running game did not change it (the values are worked out when the actor
is made, not on reading) and the setting was put back to 0. The "before" reading from run 3 is in section 13 of
`docs/core-rules.md`. If NPCs without numbers of their own get their skills from the same sum as the player, the two
multipliers at 0 make every such NPC a skill-0 shot: the player's "from 0" then has to come from the add-on (player
only), not from the settings. That is the next build step for FO-030.

## FO-036, the one reading

Nerd Rage on (perk added, health under 20 %, god mode off for it): Strength reads current 10, base 0, **permanent 0**,
temporary +10; carry weight 250 `[verified-live, n=1]`. So a timed boost does not count as permanent: the overflow can
be a plain "permanent value would pass 10" check; no list of 18 sources is needed. (Console `getpermanentav` does not
exist in this game; the connector's actor-value read and the add-on's `PermInt` give the number.) Health was put back
and Nerd Rage stays on the test character only in memory: nothing was saved.

## Settings seen live

`iMaxCharacterLevel` 50 (was 60 this morning), `fAVDSkillPrimaryBonusMult` 0, `fAVDSkillLockpickBase` 0
(`fAVDSkillGunsBase`: no such setting name). A new character: all seven stats 0, every skill read 0, health 100,
carry weight 150, action points 65 `[verified-live, n=1]`. The old test save keeps its old skill bases (1 to 4):
"taken as it stands".

## Run 2, the new game, and what blocked it

Main menu: a box "Turn off 360 Controller ..." (Ok) sits over the menu first. "New" then "Yes" through the connector
works. The new game waits in "TTW Player Holding Cell" with TTW's box "Start in Capital Wasteland (Recommended) /
Start in Mojave Wasteland". Picking the first starts the opening film (`PlayBink`): the main loop stands still while
it plays (the connector gets no answer; its hang read says `File::Movie_Update`), and one TTWVR thread sat at a read
fault (`TTWVR.dll+0x68298`, in the game's `Interface_AttachDefaultAlphaProperty`) held by the connector's crash hold
`[verified-live, n=1]`. What came after the film is in section 13. The birth scene itself (walk to the book, the
G.O.A.T.) was not played: that is the part still owed for "does the start quest carry on".

## EVP's link (FO-022)

- The heartbeat is written from the first second in play: `{"game":"fallout","gun":17231,"gunname":"10mm Pistol",
  ..."tabs":["freeze"]}` `[verified-live, n=2 starts]`.
- **The body hold works.** Control, fly off: the pretend head 1 m to the side moved the player about 52 units
  (x -13013.9 -> -12961.6). Fly on (a stand-in writing `evp.json`): the same head move, x stayed -12998.47 to the
  hundredth; 12 put-backs, each undoing 1 to 7 units of drift `[verified-live, n=1]`. The drift per pass is small but
  not zero: one frame of it may show; the picture was not looked at for a wobble.
- **The real app works with it.** `EnhancedVRPresence.exe --game <the game folder>` (built in the main root, self
  settings in a test folder): its start log says "game folder Fallout" and "the mod says: in play"; its fly key set
  `"fly": true` in `evp.json`, the game part logged "fly ON: the player is held", and closing the app ended the hold
  `[verified-live, n=1]`.
- Hand Freeze: a 32-bit layer of it (`hand_freeze_layer32.json`) is registered and switched on for this user; whether
  it actually loaded into `FalloutNV.exe` was not checked (a 64-bit shell cannot list a 32-bit program's modules).

## Other things seen

- TTWVR's `[move]` error line is there again on every start. The reader's static answer: **kNVSE** writes a jump at
  0x00895110 (the only ticked add-on that carries that address besides TTWVR itself); NV Destruction and the
  connector's companion do not. `engine-research/2026-12-22-reader/` has the file. Not yet proven by a start with
  kNVSE unticked (Titans needs it).
- Run 1 ended with the game's own quit (`qqq`) and then crashed on the way out (a `TTWVR-crash-*.dmp` written while
  shutting down). Older dumps of the same kind are in the folder from other days: not ours as far as seen, not looked
  into.
- The level-up screen's counter text lags one click behind when read through the connector ("ASSIGN 1 SKILL POINT"
  with none left): read the skill value, not the counter.
