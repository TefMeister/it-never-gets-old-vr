# FO-031 (armor as a pool): where a hit's damage becomes final, where health is taken, where armor wears

From: the background reader of the 2026-12-22 live session. For: the modding lane (FO-031, `docs/core-rules.md`
section 3). Method: the unpacked game program (FalloutNV.exe 1.4.0.525) read with `tools/core_rules/exe.py` and
two small read-only scripts in the session scratch folder (`reader/gx.py`, `reader/pat.py`), plus the rebuilt source
(fnv_decomp) for names. No game running.

How well things are known: an address, an instruction or a byte string below is `[measured]` (read from the file).
What a function or an argument MEANS is `[inferred-static]`: it comes from the rebuilt source's names (taken from
the console versions' debug names) and from how the code uses the value. Nothing here was seen running.

## The chain of one hit

| Step | Where | What happens |
| --- | --- | --- |
| 1. The hit record is filled | `HitData::Initialize...` family, 0x009B5050 to 0x009B58D0 (weapon hit, explosion 0x009B5770, impact 0x009B58D0) | raw damage goes into the hit record |
| 2. Armor is worked in | **`HitData::ReduceDamage` 0x009B5A30** (`ret 4` at 0x009B65C7; one argument: "ignore blocking"), called from 5 places, all inside step 1's functions (0x009B5623, 5702, 575C, 58AE, 5A10) | DR, then DT, ammo effects, perks, the 20 % floor, VATS; also works out how much the ARMOR will wear |
| 3. The hit is applied | **`Actor::HitMe` 0x0089A760** (`this` = the one hit; arguments: hit record, a "melee effect" byte), called from 6 places (0x0087C4DA, 0089A738, 008B91E1, 009B0503, 009C1E96, 009CBDE8) | reactions, messages, health, limbs, armor wear |
| 4. Health is taken | **`Actor::DamageHealthAndFatigue` 0x0089D6F0** (the rebuilt source's debug name is `Actor::DoDamage`), virtual slot +0x338, the same function for every kind of actor (function tables: Actor 0x01084254, Character 0x01086A6C, Creature 0x010870AC, Player 0x0108AA3C) | difficulty multiplier, then health goes down |
| 5. Armor wears | still inside `HitMe`, 0x0089D28C to 0x0089D362, **after** step 4 | one worn piece loses condition: **the player's only** |

### The hit record (the fields that matter) `[inferred-static]`, offsets `[measured]` from the code that reads them

| Offset | What |
| --- | --- |
| +0x00 | attacker (actor) |
| +0x04 | target (actor) |
| +0x08 | projectile or explosion |
| +0x10 | body part hit (1 and 2 = head: used to pick the helmet) |
| **+0x14** | **health damage**: raw going into step 2, final coming out of it |
| +0x18 | the damage as it was before armor (step 2 copies +0x14 here first, at 0x009B5AB1) |
| +0x1C | fatigue damage (the second number handed to step 4) |
| +0x20 | limb damage |
| +0x24 | blocking |
| **+0x28** | **armor wear**: how much condition the worn piece loses |
| +0x30 | weapon |
| +0x58 | flags |

### Step 2 in detail: `HitData::ReduceDamage` 0x009B5A30

In this order `[inferred-static]`: DR (actor value 18, read after `push 0x12` at 0x009B5B33) capped by a setting;
**armor wear = damage x DR x `fDamageToArmorPercentage`** (`CombatFormulas::CalcDamageToArmor` 0x006462E0, called at
0x009B5C58, stored to +0x28 at 0x009B5C69; it is 0 when the hit carries fatigue damage); damage x (1 - DR) stored
at 0x009B5C7C; DT (actor value 76, `push 0x4C` at 0x009B5C85), plus blocking, minus the attacker's perks; damage
- DT; then **armor wear += min(DT, damage - floor) x `fDamageToArmorPercentage`** (setting object 0x011CF0FC, used
at 0x009B6309, stored at 0x009B632F); the 20 % floor (setting object 0x011CED4C); the weapon's own resistance; the
VATS multiplier for the player.
So today armor wears by 35 % of what DR and DT took away, not by a share of the whole hit.

### Step 3 and 4: the exact place where the number is final

Inside `HitMe`, the hit record is at `[ebx+8]`, the actor being hit at `[ebp-0x18]` `[measured]`.
- 0x0089AC75 to 0x0089AC96: the four numbers are copied out of the record once (health +0x14 into `[ebp-0x68]`,
  fatigue +0x1C into `[ebp-0x6C]`, +0x18 into `[ebp-0x70]`, +0x24 into `[ebp-0x74]`). Nothing writes `[ebp-0x68]`
  or `[ebp-0x6C]` again. This is after the "hand it to the main thread" early exit at the top of the function, so
  it runs once per hit.
- **0x0089B26B to 0x0089B28D: the call that takes health.** Bytes:
  `8B 53 08 8B 02 50 51 D9 45 94 D9 1C 24 51 D9 45 98 D9 1C 24 8B 4D E8 8B 11 8B 4D E8 8B 82 38 03 00 00 FF D0`.
  It pushes the attacker (`[hit record]+0`), the fatigue damage, the health damage, puts the hit actor in `ecx` and
  calls slot +0x338. The answer (one byte in `al`) is stored at 0x0089B28F.
- Inside `DamageHealthAndFatigue(health damage, fatigue damage, attacker)` 0x0089D6F0 (`ret 0xC`):
  0x0089D70E leaves at once when the target cannot be hurt (a check on its magic target part);
  **0x0089D72E calls `Actor::DifficultyLevelAdjustHealthModifier` 0x008808A0: the difficulty multiplier**, the
  result is in `[ebp-4]`; then the combat bookkeeping; then
  **0x0089D81B to 0x0089D82B: `push attacker; push -damage; push 0x10; call [slot +0x3AC]`** = "lower actor value
  16 (health) by this much". That is the very last step before health moves. Bytes at 0x0089D81B:
  `6A 10 8B 55 F8 8B 02 8B 4D F8 8B 90 AC 03 00 00 FF D2`.
- ⚠️ Slot +0x338 is called from about 18 other places in the program too (a byte-pattern search, so some may be
  other classes that happen to use the same slot number): 0x004773C7, 005D0883, 00829CF0, 0087C292, 00889B6D,
  0088A8E2, 00890BA7, 008A648D, 008DB200, 008DB229, 008E344E, 008E3487, 008E3828, 008E3879, 008E392C, 008F9B26,
  008FA51F, 00902EF9. So falls, scripts and other sources take health through step 4 WITHOUT a hit record. Poison,
  radiation and chems lower health as effects and do not pass here at all. `[inferred-static]`

### Step 5 in detail: where armor condition goes down on a hit

`HitMe` 0x0089D276 to 0x0089D362 `[measured]`, meaning `[inferred-static]`:

```
0089D279  call [slot +0x22C](0)      ; dead? then skip
0089D28C  hit record +0x28 > 0 ?     ; armor wear worked out in step 2
0089D2AB  call [slot +0x360]         ; "is this the player?" (player's version 0x008D0360, a character's 0x0047C850)
                                     ;   -> NOT the player: skip. NPC and creature armor never wears from hits.
0089D2BE  body part 1 or 2 ?         ; head -> helmet, else body armor
0089D2EB  call 0x0089D8B0            ; Actor::GetRandomWornArmor(helmet?): helmet = worn slot 0, else slot 1;
                                     ;   body = slot 2 (through Actor::GetArmorBeingWorn 0x00891B90)
0089D2FF  push 0; push wear; push piece; call [slot +0x3C8]   ; Actor::DamageEquipment(piece, amount, ignore skill)
```

`Actor::DamageEquipment` 0x00891360 (slot +0x3C8; `ret 0xC`; the player's version 0x009508B0 first asks one
question, most likely god mode, then calls the same function at 0x009508DC):
- runs perk entry point 68 over the amount (0x008914A0);
- new condition = old - amount, anything under 1 becomes 0; read with `ItemChange::GetItemHealth` 0x004BCDB0
  (argument: 0 = points, 1 = per cent), written with `ItemChange::SetItemHealth` 0x004BD030 (call at 0x0089162C);
- shows the "armor is badly damaged" message when it drops under 25 %, then calls slot +0x3C4 (the actor's armor
  numbers are worked out again);
- **armor at 0 stays worn**: only a weapon at 0 is taken out of the hands. This fits section 3's "it stays worn
  (looks) but protects nothing".

Other callers of `GetRandomWornArmor`: 0x0080D386 and 0x008AFCC5 (not read).

## Suggested hook: the health call inside HitMe (0x0089B287)

**Where:** the last 8 bytes of the block above, `8B 82 38 03 00 00 FF D0` at 0x0089B287
(`mov eax, [edx+0x338]; call eax`), become `call our_step` + 3 fill bytes.

**What our step has in its hands at that moment** `[measured]` for the registers and the stack, by the code before it:
- `ecx` = the actor being hit; `edx` = its function table;
- on the stack, in order: health damage (float, **final except for the difficulty multiplier**), fatigue damage
  (float), attacker (pointer, may be 0);
- `ebx` still holds HitMe's frame, so the hit record is `[ebx+8]`: body part (+0x10), weapon (+0x30), the damage
  before armor (+0x18), the game's own armor wear (+0x28).
- It must end by doing what the 8 bytes did: call the actor's slot +0x338 with the (changed) numbers and hand back
  its `al`; that function removes its own 12 bytes of arguments.

**What our step does (the step order of section 3: 1 hit worked out, 2 OURS, 3 health taken):**
1. pick the worn piece the way the game does (`Actor::GetRandomWornArmor` 0x0089D8B0 with "head hit?"; or always
   body armor, a design choice);
2. read its condition (`GetItemHealth(0)`), take off as much of the damage as the piece has left by calling the
   actor's own slot +0x3C8 (so the 25 % message, the refresh and the god-mode check stay the game's), read the
   condition again: **the difference is what the armor really soaked up** (perk entry 68 may have changed the
   amount), and that difference is what is taken off the health damage on the stack;
3. set the hit record's +0x28 to 0: the game's own wear step at 0x0089D28C reads that field later in the same
   function and then does nothing, so the armor is not worn twice. (Ours runs before it; no second patch needed.)
4. log: damage in, armor before and after, health damage out.

**Why here and not somewhere else:**
- It is after everything that shapes the hit (step 2 and the first part of HitMe) and before the one call that
  takes health, and it still has the hit record. Step 4's own inside (0x0089D81B) is "more final" but has no hit
  record and also serves falls and scripts.
- It is a call site, not a function start, so it does not collide with add-ons that hook the start of `HitMe` or
  `DamageHealthAndFatigue`. The add-on's own "is this still the game's code" check should compare the 36 bytes
  quoted above. Whether another add-on in the list already sits on 0x0089B287 was not searched (the scan for
  FO-037 can be re-run with this address range in a few seconds: `scan_dlls.py 0089B26B 0089B290 <dlls>`).

**Things the main session has to decide or look at, found on the way:**
- **Difficulty.** The multiplier is applied inside step 4, after our step. Armor would then soak up "unscaled"
  damage while health takes scaled damage. To have both scaled, our step can call 0x008808A0 itself
  (`this` = the hit actor, arguments: value, attacker; it is used with a negative value and the result negated).
- **"DT and DR no longer reduce anything"** is a second change, in step 2, not at this hook: by the time our step
  runs, +0x14 is already reduced. The untouched number is kept at +0x18, but it is copied before the ammo effects,
  the perks and the VATS factor, so using it would lose those. Cleaner: make DR and DT read as 0 inside
  `ReduceDamage` (the two reads at 0x009B5B33 and 0x009B5C85); blocking adds to DT there, so blocking would need
  its own word. Not designed here.
- **NPCs.** The game wears armor for the player only (the test at 0x0089D2AB). Our step can serve everyone, but an
  NPC's armor usually has no condition entry of its own, so it starts as "full": every NPC would have the whole
  pool. Creatures wear nothing: no pool. `[inferred-static]`
- **Explosions and anything else that goes through HitMe** get the same treatment for free. Falls, poison,
  radiation, scripts do not pass this spot (see the ⚠️ above): they keep hitting health directly unless that is
  wanted otherwise.
- **Helmet or body:** the game's pick (head hit = helmet, slot 0 then 1; else body, slot 2) means a head shot on a
  player with no helmet finds no piece at all and goes straight to health. Section 3 leaves "helmets as a second
  pool or added to the body armor" open; this is where that choice lands.

## Addresses in one list (all `[measured]` as addresses, names `[inferred-static]`)

- `HitData::ReduceDamage` 0x009B5A30; armor wear stored at 0x009B5C69 and 0x009B632F; end 0x009B65C7
- `CombatFormulas::CalcDamageToArmor` 0x006462E0; `fDamageToArmorPercentage` object 0x011CF0FC (used at 0x006462ED
  and 0x009B6309)
- `Actor::HitMe` 0x0089A760; numbers copied 0x0089AC75; health call 0x0089B26B..0x0089B28D; wear block
  0x0089D28C..0x0089D362 (wear call 0x0089D31A)
- `Actor::DamageHealthAndFatigue` 0x0089D6F0 (slot +0x338); difficulty call 0x0089D72E -> 0x008808A0; health taken
  0x0089D82B (slot +0x3AC, actor value 0x10)
- `Actor::DamageEquipment` 0x00891360 (slot +0x3C8; player 0x009508B0); `Actor::GetRandomWornArmor` 0x0089D8B0;
  `Actor::GetArmorBeingWorn` 0x00891B90; `ItemChange::GetItemHealth` 0x004BCDB0; `ItemChange::SetItemHealth`
  0x004BD030
- "is the player" slot +0x360; "is dead" slot +0x22C
- Rebuilt source: `src/fallout/ai/actor.cpp` (HitMe around line 124430, DamageEquipment 99308, DoDamage 101629),
  `src/staging/blk_009a0000_od.cpp` (ReduceDamage around line 8415), under the local fnv_decomp copy
  (`D:/claude video game stuff/decomps/fnv_decomp`).
