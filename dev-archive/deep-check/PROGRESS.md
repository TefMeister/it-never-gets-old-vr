# Deep check: progress

`/dc` reads this mod's own code area by area, with no game running, and writes what is wrong into `FINDINGS.md`.
A file whose code has not changed since the commit named here is skipped next time; one that has changed gets only
`git diff <that commit> -- <file>` read.

## The areas (by what the player would notice)

| Area | Files | Lines, about | State | Read at | Findings |
| --- | --- | --- | --- | --- | --- |
| The core rules (points, levels, armor, chems, traits, kit) | `core-rules/`, `tools/core_rules/` | 1,460 add-on, 360 its tests, 2,950 plugin builder and checkers | **read 2026-12-23**, except some checkers (below) | `f2e6176` | DC-001 to DC-009 |
| Hands and body link (EVP) | `evp/ngo_evp.cpp` | 200 | not read | | |
| Slower days | `bridge-mods/Bridge - slower days/` | 60 | not read, and not in today's list: only if it ever comes back | | |
| Menu and words | `menu-right/`, `tools/menu_*`, `tools/game_font.py`, `tools/console_type.py` | 1,300 | not read (the menu mod is not in the list any more: read last) | | |
| The desk picture (our tool, never part of the list) | `desk-shim/` | 550 | not read | | |
| Desk starts, saves and installing | `tools/rung_*`, `ladder*`, `save_*`, `ingo_*`, `ttw_vr_*`, `mo2_style*`, `list_rename`, `install_guide_check`, `collect_run` | 2,900 | not read | | |
| Water, sky and picture tools | `tools/water_*`, `sky_*`, `dither_pso`, `picture_mood`, `clip_flickers` | 1,500 | not read | | |

**Next:** hands and body link (in the test profile only) together with the core rules' checkers named below as not read, one run. Then
desk starts, saves and installing: that area touches saves.

## The machine's pass, 2026-12-23 (at `f2e6176`)

- A clean build of a copy in a scratch folder with every warning and the compiler's deep analysis on: built, 0 deep warnings in
  all six files. Ordinary ones: only "a number is kept in memory" notes and one wrong sign mark in a log line (DC-009).
- The mod's own checks: 11 of 11 passed (15.5 s). None of them could have caught DC-001: they check that the game's function is the
  one we expect, not what it answers for a hat.
- File sizes: none over 800 lines (`ngo_core_rules.cpp`, 761, is the closest). No Lua in this area.
- Names nobody uses: none in the add-on; one empty step in the plugin builder (DC-009).
- The newest kept log (2026-12-22 19:55, rules 1 to 12): all twelve on, nothing against the code.

## The core rules: the files

The reader wrote most of this code in the same session. An outside eye would be worth more; what helped was reading the game's own
functions again instead of trusting our notes about them. Three findings came from there.

Read whole, 2026-12-23, at `f2e6176`:

- `core-rules/`: `ngo_core_rules.cpp` `ngo_armor_pool.cpp` `ngo_toughness.cpp` `ngo_perk_page.cpp` `ngo_starter_kit.cpp`
  `ngo_chems.cpp` `ngo_shared.h` `build.bat`
- `core-rules/test/`: `perk_page_test.cpp` `starter_kit_test.cpp` `chems_test.cpp` `toughness_test.cpp` `mutate_addon.py`
  `build_test.bat`
- `tools/core_rules/`: `build_plugin.py` `esm.py` `chems.py` `traits.py` `books_even.py` `exe.py` `check_addon_sites.py`
  `check_all.py` `install_test.py` `toughness_table.py` `perm_stats.py`

Read in part: `tools/core_rules/armor_creature_list.py` (the armor half).

Not read (still owed to this area; none of them runs in the game): `check_plugin.py` `check_traits.py` `mutate_plugin.py`
`count_books.py` `skill_books.py` `check_world_sources.py` `check_clinic.py` `perk_reach.py`, the small one-off list makers beside
them, and `reader/`.

Read of the game itself, only what our code calls or takes over (rebuilt source and program file 1.4.0.525): the hit step and its
armor, limb and health parts, the worn-piece lookup, wear and condition, the level-up click, the skill sum, the two start-screen
commands, the script runner's line step; of the list: the start quests of both games, the G.O.A.T., the 8-Ball; and xNVSE 6.4.9's
save handling.

Could not be judged by reading: how tough helmets, armor and robots feel; whether a text fits its box; whether the birth scene looks
right without the book.
