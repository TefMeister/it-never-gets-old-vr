# 2026-12-23 (mod lane): FO-031, JIP LN's hit maths IS on in this list; DR and DT are switched off where they are read

Supersedes: the "What is inferred" and choice list (3) of
`2026-12-22-reader-fo-031b-other-add-ons-already-on-the-hit-path.md`, and the "make DR and DT read as 0 at
0x009B5B33 and 0x009B5C85" idea of `2026-12-22-reader-fo-031-where-a-hit-becomes-health-and-armor-wear.md`.
Everything else in those two files stands.

- JIP LN's replacement of `HitData::ReduceDamage` (0x009B5A30) is an OPTIONAL patch (number 1, ini key
  `bIgnoreDTDRFix`); `HOOK_INIT_JUMP` only prepares it. In this list the key is 1 (`JIP LN Settings INI`), so JIP's
  `CalculateHitDamageHook` works out every hit. `[measured]` the ini and JIP's public source
  (jazzisparis/JIP-LN-NVSE, `internal/patches_game.h`); not seen running.
- For two of the callers (return addresses 0x009B5628, 0x009B5707) JIP only notes the call and does the maths later,
  from its own hook where the hit location is set. So a wrapper around the call sites of 0x009B5A30 cannot bracket
  the maths. `[measured]` from the source.
- JIP reads DR and DT as `target->avOwner.GetActorValue(18 / 76)`: slot 3 of the actor-value part's function table.
  The game's own function reads them through the same table. So the one place that serves both is the table.
- JIP's wear piece (0x0089D2FF) takes `min(a share of the piece's full condition, hit record +0x28)` and calls the
  PLAYER's DamageEquipment directly: with +0x28 zeroed by our step the game's test at 0x0089D28C skips the block.
- The function tables of the actor-value part (`tools/core_rules/reader/av_tables.py`): actor 0x0108418C and
  character 0x010869A4 (slot 2 = 0x00880580, slot 3 = 0x008805F0), creature 0x01086FE4 (0x008D4840, 0x008D4870),
  player 0x0108A974 (0x0093AC20, 0x0093ACB0). `[measured]`
- `Actor::DifficultyLevelAdjustHealthModifier` 0x008808A0 is `value x multiplier` (thiscall: value, attacker;
  `ret 8`), so the multiplier is what it returns for 1.0. `ItemChange::GetItemHealth` 0x004BCDB0 returns a float
  (one byte argument: 0 = points). `Actor::GetArmorBeingWorn` 0x00891B90 goes through the actor's inventory data and
  hands back 0 when there is none, so asking a creature is safe. All `[inferred-static]` from the disassembly.

What was built on this: `docs/core-rules.md` section 17, `core-rules/ngo_armor_pool.cpp`.
