# 2026-12-22 (evening): the third build's desk start; "own points" are the BASE value

Session: /lm on the Build PC, Fable, Tefa at the PC now and then. Profile `TTW VR - MCP` on the OpenXR Simulator, VR
Bench on, everything through the fnv connector, god mode on (the health watch). Four starts: two on the test save
(Capital Wasteland, level 2), two tries at a new character. Nothing was saved in the game. The session was cut short
by usage; what was not reached is listed at the end.

## 1. Two faults found live and fixed the same session (the fixed add-on is INSTALLED in the test profile)

**Rule 12 switched itself off.** `lever 12: the bytes at 0x004839C0 are not the game's own: LEFT ALONE`. Another add-on
of the list rewrites the game's form lookup in place (first bytes `3E 8B 0D C0 54 1C 01 8B 44 24 04 33 D2 F7 71 04`,
a faster version with the same call shape). We only CALL it. Fix: no strict byte check there; a log line says it was
rewritten, and each answer is checked (the form's own id is the id asked for). After the fix:
`lever 12: 14 of 14 clinic lines found, 14 condition(s) changed` `[verified-live 2026-12-22, n=1]`.

**Rule 9 looped instead of freeing a point.** With a bobblehead's ability on the player:
Strength base 5 + bobblehead = **permanent 6** (connector: base 5, permanent 6, permanent modifier 1)
`[measured live, n=2]`. So a bobblehead's point IS inside the permanent value. The add-on read "own points" from the
permanent value: own 10 + world 1 was seen, `SetAV 9` wrote base 9, the permanent value stayed 10, and the rule fired
on every check (`!! the stat did not move as asked`). The SPECIAL screen showed 7 for base 5 + bobblehead (the game's
row base is the permanent value 6, plus our "extra" 1).
`[disproved 2026-12-22 evening, live]` note 22d's "the game counts NONE of the world's points as permanent". Nerd
Rage's +10 did read as temporary (note 22c); a bobblehead's ability does not. Why the two differ: not looked at.
Fix: `OwnInt()` = the ActorValueOwner's base value (virtual 0) for the seven stats, everywhere "own" is meant (the
ceiling, the room, the sums, rule 9, rule 11). Rule 11 also writes the row's `_BaseValue` = own, or Done would have
written the bobblehead's point into the own points. Skills still read the permanent value.
For the engine library: *`SetAV` on the player writes the base value; a lasting ability from `addspell` lands in the
permanent modifier; the SPECIAL screen's row base is the permanent value.*

## 2. What the fixed build showed `[verified-live 2026-12-22, simulator, n=1 each unless said]`

| Check | Result |
| --- | --- |
| rules 8, 9, 10, 11 "on" at load; rule 12 after the fix | yes (n=2 starts; rule 12 n=1) |
| the Raider 0605235B | Guns 34, Melee 32, Unarmed 28, Explosives 15, Sneak 19 (n=2 starts). F-513 marked fixed |
| rule 8 for the player | `the player's Guns: the game's own sum 15 -> 0` for all skills. A NEW character's skills at 0: not seen |
| a bobblehead counted | `the world's points: 0 0 0 0 0 0 0 -> 1 0 0 0 0 0 0 (has: BobbleStrength)` |
| the overflow | own 10 + bobblehead: `own -> 9, 1 free point(s) wait now`, the SPECIAL screen opened with 1 point |
| the SPECIAL screen shows own + world | Strength row "10" (own 9 + 1), no + arrow on it; + only on the stats under 10 |
| a screen closed by force | `closed: 0 of 1 point(s) placed, 1 still wait`; it came again (with the next level's point: 2) |
| level-up, Perception 1, Lockpick 10 | row maximum 10, no + arrow on Lockpick, a click there changed nothing, 6 points spent, Continue closed it. Melee's maximum 100 with own Strength 9 + bobblehead |
| level-up with all seven at 0 | `room 0: 0 handed out, 6 carried`; Continue went on at once |
| the next level-up | `the game's sum 9 -> 12 (6 + 6 carried)`; banked points came back when Intelligence went 0 -> 5 |

Not seen: the refusal's own log line (`+ on Lockpick refused`): the game's layout already swallowed the click.
A point PLACED on the SPECIAL screen in a stat that holds a world point (what Done writes): `[inferred-static]`.
The SPECIAL screen showing 0 for a stat at 0 (F-512): the floor byte was written (`shown floor 1 -> 0`), the screen
itself was not looked at with a stat at 0: F-512 stays open.
Seen on the way: the Skilled trait's +5 counts toward a skill's ceiling (Lockpick set to 10 read 15, 5 were banked):
one more line for the traits read-through (`docs/core-rules.md` section 12).

## 3. F-514, the quit: it is inside TTWVR

Asked to quit (`qqq`) on the simulator, the game stops for good: two faults inside `TTWVR.dll` (+0x68298 on a worker
thread with a far-terrain model on its stack, +0x1B53C4 on the main thread), while the main thread sits in the memory
manager's free called from Stewie's Tweaks. In the test profile the connector's crash hold parks them, so it looks
like a freeze; without it, it is the crash dump of the earlier runs. Our two add-ons are not on those stacks
`[measured, n=1]`. The game had to be force-closed twice (nothing saved, no save file touched). KUPOkinz's to fix;
ours to report when Tefa wants.

## 4. The clinic's implant count (the session's reader, `engine-research/2026-12-22-reader/2026-12-22-reader-clinic-implant-count.md`)

In this list the clinic has NO limit by Endurance: the only script that sets `bImplantLimitReached` sits in
FalloutNV.esm's greeting 0014B057, and YUP TTW's winning version of that line has no script `[measured from the
records; that it never becomes 1 in play: inferred-static]`. So own Endurance 0 buys all nine. Options for Tefa are in
the inbox file (leave it; own + world Endurance; a fixed number).

## 5. Not reached (usage ran out)

- The new character: every skill 0, the SPECIAL screen's 0, the birth scene to the baby book and the G.O.A.T.
  A new game was started (New, then Yes, through the connector); the game window stayed black for two minutes in the
  holding cell 10007B77 and the session ended there. Not known whether that is the start box waiting or a fault.
- The clinic's dialogue itself at own 10; the start with kNVSE and Titans unticked (FO-037).
- My own slip: pressing New with the menu named (`menu=StartMenu`) right after the controller box crashed the game
  (the main menu's click handler, id 0). Without the menu name, a few seconds later, it worked.
