# Traits, Educated, the starter kit and the chems: what the game does today (read before building)

2026-12-23, `/pd`, no game started. Everything here is `[inferred-static]` unless a line says otherwise. It is the ground the
four batches of this day stand on (`docs/core-rules.md` section 24 says what was built).

## Traits (FO-029, FO-038)

- The trait screen leaves out a trait whose "can be taken" byte is 0, the same byte the perk list reads (0x007E6B00 calls
  0x005EB5E0 for each one). So Logan's Loophole and Tag! go with one byte each.
- **Nine** effects of glasses ask for Four Eyes, not seven: `EnchFourEyesGlasses`, `EnchFourEyesHat`, `EnchClothingLuckyShades`,
  `DLC03LagBoltsShadesEffect`, `DLC04EnchClothingDesmondGlasses`, `DLC04EnchClothingLabGoggles`, `NVDLC03ScienceGlassesOE`,
  `NVDLC03MadScienceGlassesOE`, `NVDLC03LobotomiteGogglesOE`. Each gives Perception (+2, Lucky Shades +3) to whoever has the
  trait. `EnchFourEyesHat` alone has a second line: +1 for whoever does NOT have it.
- Hoarder's +25 was moved into an ability by the bug-fix pack TTW ships with (its own record, which we cannot point at without
  taking that file as a master). Strong Back, the other carry perk, is an ability too.
- The step "damage" is 0, "limb damage taken" 6, "experience" 9, "buying price" 17, "carry weight" 22, "spread" 34, "reload speed" 37,
  "run speed" 42; how many things each step is told about (owner, weapon, target) was copied from a perk of the list that uses it.

## The bonus packs (FO-035)

- The menu is the quest `TTWPreorderMenuQuest` (taleoftwowastelands.esm 001BE7), started with the game. Its script opens the menu once
  Vault 101 (CG04) or Goodsprings (VCG01) is done. The four pack quests do not start by themselves; only the menu starts them, and
  `TTWStartScript` stops them at the start of a game. So taking "starts with the game" off the menu quest ends it.
- A save in which that quest is already running keeps running it: seen only from a new game, or with `StopQuest`.

## Leaving Vault 101 (FO-035)

- The vault's exit door sets stage 150 of `CG04` (fallout3.esm 014E86) after the last "change your character" question; stage 200
  completes the quest, gives 200 experience and lets the player level up.
- The five things: Stimpak 015169, purified water 0151A3, 10mm round 004241, bobby pin 00000A, bottle cap 00000F, all falloutnv.esm.

## The level-up screen (FO-040, FO-050)

- A click on a perk takes the pick off EVERY other perk first (call at 0x00785B2C to 0x00787850, "deselect all"), then marks the one
  clicked. So two picks in one level-up need that call too: with room left, nothing may be cleared.
- "Done" is alive only while picked = picks (0x00785990 hides it otherwise). Closing gives a rank for every marked perk (0x007851D0
  walks the whole list), so more than one works there.

## Running effects on a person (FO-031)

- A person's running effects hang on the part at actor +0x94, its table's third entry gives the list. One effect: size +0x1C
  (the public source calls the fields by shifted names: +0x04 is the time passed, +0x1C the size, +0x20 the duration), the
  spell +0x08, which line of it +0x0C, in force +0x10, applied +0x11, ended +0x12 and +0x13, kind of spell +0x2C, actor value +0x48.
- The game itself treats an effect as working when "applied" is set, "in force" is set and neither "ended" byte is
  (0x00804560). A line whose condition fails has "in force" 0, so Nerd Rage above a fifth of the health does not count.
- A harmful line's size is made negative when it starts (0x0082BD20).
- What protects by percent is actor value 18, by points 76. Effects that write them: `IncreaseDamageResistance`,
  `ChemIncDmgResistPsycho`, `ChemIncDRMorphine`, `ReduceDamageResistance`, `IncreaseDamageThreshold`, `NVDLC03ReduceDT`.
