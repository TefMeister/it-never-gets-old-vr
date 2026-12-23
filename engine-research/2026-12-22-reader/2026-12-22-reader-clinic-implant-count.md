# 2026-12-22 (mod lane, the session's background reader): where the clinic limits the NUMBER of implants  [FO-036]

Read-only work, no game touched. Everything is read out of the plugin files of the installed list (both profiles,
`TTW VR` and `TTW VR - MCP`: the same 28 plugins, the test profile adds only our own). New readers, both in
`tools/core_rules/reader/`:

- `clinic_count.py` (`what`, `doctor`, `quest`, `rec`, `names`, `cond`): prints dialogue lines with every condition
  decoded, the spoken text and the result script.
- `clinic_varscan.py <quest> <variable number>...`: which COMPILED scripts touch a quest variable, in winning AND
  losing versions of a record (a line an override removed is printed with `LOSER`).

## The short answer

**In the installed list there is no limit by Endurance at all. YUPTTW.esm removed the one script that made it.**
The clinic sells until all nine implants are bought, whatever the player's Endurance, 0 included. `[measured]` from
the records; never seen in the running game.

## 1. How the limit is built (FalloutNV.esm)

Quest `vDialogueMedicalClinic` (001474CB), script `vDialogueMedicalClinicScript` (0014CCDA): variables only, no code
blocks. `[measured]`

| variable | number | what it is |
| --- | --- | --- |
| `nImplantsInstalled` | 13 | the count of implants bought |
| `bImplantLimitReached` | 14 | the "no more for now" flag |
| `bInstalledStrength` ... `bInstalledLuck`, `bInstalledDT`, `bInstalledRegen` | 2 to 8, 11, 12 | one per implant |
| `bUsanagiMentionedImplants` | 1 | the doctor has told about implants |

**The count goes up** in the result script of the ten "Here's the caps" lines (nine implants; Intelligence has two
lines): `set vDialogueMedicalClinic.nImplantsInstalled to (... + 1)`. Lines 14C128 (Strength), 14C509 (Endurance),
14C50A (Perception), 14CCC9 (Regeneration), 14CCBC (Sub-Dermal Armor), 14CCAC (Luck), 14CCBE (Agility), 14CCB4 and
14CCAF (Intelligence), 14CCD7 (Charisma). All ten are won by FalloutNV.esm. Each also does `player.AddPerk
Implant<Stat>Perk`, takes the caps and ends the talk. `[measured]`

**The flag is set in exactly one place in the whole load order**: the doctor's greeting "You're back. Do you need
medical attention?" (INFO 0014B057, topic GREETING 000000C8), in **FalloutNV.esm's** version of that line
`[measured]`:

```
short nPlayerEndurance
set nPlayerEndurance to (player.GetBaseActorValue Endurance)
if (vDialogueMedicalClinic.nImplantsInstalled) == (nPlayerEndurance)
  set vDialogueMedicalClinic.bImplantLimitReached to 1
else
  set vDialogueMedicalClinic.bImplantLimitReached to 0
endif
```

The compiled code says the same as the text: function 0x1115 (= 277, GetBaseActorValue), stat 7 (Endurance), then
`==`. `[measured]`

**The flag is read** by two lines of the topic "I want to buy an implant." (DIAL 0014BF96). The topic's five lines,
in the game's order (all have `GetIsID DoctorUsanagi == 1` on Subject as their last condition; all conditions AND)
`[measured]`:

| line | winner | conditions (GetQuestVariable = function 79, on Subject) | says |
| --- | --- | --- | --- |
| 00164AFF | YUPTTW (text only) | var 1 == 1, **var 13 == 0**; said once | "your body may be able to handle only a limited number of implants" + the list |
| 0014BF97 | FalloutNV | var 1 == 1, **var 13 == 0** | the list |
| 00164B00 | FalloutNV | var 1 == 1, **var 13 == 9** | "you've already bought everything I had" |
| 00164B01 | FalloutNV | var 1 == 1, **var 13 > 0**, **var 14 == 0** | "you're healthy enough to handle another one" + the list |
| 00164B02 | YUPTTW (text only) | var 1 == 1, **var 13 > 0**, **var 14 == 1** | "you can't handle any more implants right now"; shows the message `ImplantEnduranceMessage` (001658BE, "Not Enough Endurance") |

The condition fields as stored in the file (28 bytes: type byte, 3 unused, value as float, function, 2 unused,
parameter 1, parameter 2, run-on, reference):

- 164B01 "var 14 == 0": `00 000000 | 00000000 | 4F00 0000 | CB741400 | 0E000000 | 00000000 | 00000000`
- 164B02 "var 14 == 1": `00 000000 | 0000803F | 4F00 0000 | CB741400 | 0E000000 | 00000000 | 00000000`
- 164B01 / 164B02 "var 13 > 0": `40 000000 | 00000000 | 4F00 0000 | CB741400 | 0D000000 | ...`
- 164B00 "var 13 == 9": `00 000000 | 00001041 | 4F00 0000 | CB741400 | 0D000000 | ...`
- 14BF97 / 164AFF "var 13 == 0": `00 000000 | 00000000 | 4F00 0000 | CB741400 | 0D000000 | ...`

No global, no perk, no other dialogue line, terminal, package or script anywhere reads variable 13 or 14: variable
13 is read by these five lines only, variable 14 by the last two only. `[measured]` (conditions of all 74 lines of
the quest decoded; compiled scripts of every SCPT, QUST, INFO, TERM, PERK, PACK, IDLE and MESG record of all indexed
plugins scanned.)

**Why it was "not found by name":** the script search (`grep_scripts.py`) reads winning records only, and the one
script that names the flag sits in a losing version.

## 2. What the installed list really does

**YUPTTW.esm overrides the greeting 0014B057 and its version has no result script at all** (same text, same
condition; the script, its variable and its two references are gone). `[measured]` Nothing in YUPTTW.esm,
TaleOfTwoWastelands.esm or any other plugin of the list sets variable 14 instead: no record of YUPTTW names the
quest except 21 dialogue lines, each compared field by field with FalloutNV.esm's version; the words
`ImplantLimitReached` and `nPlayerEndurance` occur in FalloutNV.esm only. No text file under the mods folder names
the quest or its variables either. `[measured]`

So `bImplantLimitReached` stays 0 for the whole game, line 164B02 can never be said, and the clinic sells every
implant up to the ninth. `[inferred-static]`

What is NOT checked: whether some add-on (a .dll) writes that variable in the running game. Nothing suggests it.
`[hypothesis]` A one-line live check settles it: `GetQuestVariable vDialogueMedicalClinic bImplantLimitReached`
after greeting the doctor a second time (0 = as read here).

Why YUP took the script out is not written in the file. `[hypothesis]`: because of how badly it worked (next point).

## 3. How the plain game's limit behaves (for the day the script comes back)

Read off the script and the five lines above `[inferred-static]`:

- It reads **GetBaseActorValue**: the player's own points, without what abilities add. Each implant is a perk whose
  one entry is an ability (`ImplantEndurancePerk` 0014C12E -> `ImplantEnduranceBoost` 0014C12F, +1 Endurance), and a
  bobblehead is an ability too, so neither moves the number the script reads. `[measured]` for the records; that
  "base" leaves abilities out is the project's own earlier reading (note 22e), not re-read here.
- It compares with `==`, not "at least". The flag is 1 only when the count is exactly the own Endurance.
- It runs only in the "You're back" greeting, never in the first greeting (0014B056, said once).
- The two lines for "no implant yet" (count == 0) do not read the flag.

So with **own Endurance 0** the plain game would sell the first implant anyway (count 0: flag not read), and after
it the count is 1, never equal to 0, so the flag stays 0: **all nine are sold**. With own Endurance 3 it stops at 3.
An own Endurance that drops below the count (our rule 9 takes an own point away when the world gives one) also slips
past the `==` for good.

## 4. What could be built (the rule is Tefa's to choose; nothing here is built)

In memory a condition's first parameter is the quest itself, not its id `[hypothesis]` (the project's own lever 12
compares function and the stat number only; a new lever that matches on the quest has to read one condition live
first). The lines are looked up by id exactly as lever 12 does.

**Option A: no count limit (what the list already does).** Each implant is one world point bought for caps; the
ceiling of nine and the price stay. Nothing needs building. Two small things would make it hold:
- a line in `check_clinic.py` that fails when any winning record sets variable 14 (so a list change that brings the
  script back is noticed; `clinic_varscan.py` already prints it);
- optional belt in lever 12: on line 164B02 change the value of "var 14 == 1" from 1 to 2 in memory. The refusal can
  then never be said even if a patch restores the script. One number, data only, same walker as lever 12.
- The doctor still says once "your body may be able to handle only a limited number of implants" (164AFF). It is a
  spoken line; removing the sentence means a plugin record and leaves the voice file out of step.

**Option B: limit by own + world Endurance (the number the player sees).** Needs someone to set the flag again,
since nothing does:
- in the add-on: write variable 14 of the quest when the talk with the doctor starts (count >= own + world
  Endurance -> 1, else 0), with rule 9's count of world points; or
- in the plugin: our own version of greeting 0014B057 with a script again, `>=` instead of `==`, reading
  `GetPermanentActorValue Endurance` (own + abilities). That overrides YUPTTW's line, and the first greeting needs
  the same script or the first visit is not counted.
- Either way the two "no implant yet" lines (14BF97, 164AFF) do not read the flag, so "Endurance 0 buys none" needs
  them changed too (their "var 13 == 0" joined by a flag check, or the count compared differently). And the
  Endurance implant raises the limit it is counted against.

**Option C: a fixed number.** The cheapest spot is line 164B00, "var 13 == 9": change the 9 in memory to N. The
doctor then says "you've already bought everything I had available" at N. It is an `==`, so it holds only because
the count goes up by exactly 1 each time; line 164B01 ("you're healthy enough") is tried after it in the same
topic, so at exactly N the refusal wins. One number, data only.

**Option D: the plain game's rule back (own Endurance).** Possible (our plugin restores the script), but with own
points starting at 0 it behaves as section 3 says: it limits nobody at 0 and locks players in between. Listed for
completeness.

## 5. Ready lines for the notes (tags as they stand)

- The implant count is `vDialogueMedicalClinic.nImplantsInstalled` (variable 13), raised by the ten purchase lines.
  `[measured]`
- The Endurance limit is the flag `bImplantLimitReached` (variable 14), set only by the result script of greeting
  0014B057 in FalloutNV.esm with `GetBaseActorValue Endurance` and `==`, read only by lines 164B01 and 164B02.
  `[measured]`
- YUPTTW.esm's winning version of 0014B057 has no script; in the installed list nothing sets the flag, so the clinic
  has no Endurance limit. `[inferred-static]`, to become `[verified-live]` with the one console read in section 2.
- Hard ceiling: nine (line 164B00, count == 9). `[measured]`

Commands to repeat it (from `tools/core_rules/reader/`, no game):
`python clinic_varscan.py falloutnv.esm:1474CB 13 14` · `python clinic_count.py quest falloutnv.esm:1474CB` ·
`python clinic_count.py rec falloutnv.esm:14B057`

Side note for the tool: `esm.raw_data` fails on our own plugin when the file on disk is newer than the record index
(offsets past the file's end); `clinic_varscan.py` skips such a file and says so.
