# Everything we make, sorted by the mod it belongs to (FO-044)

Tefa, 2026-12-22: everything we do is sorted into categories that can each become a working mod of its own, and *"this
way of running the game, with 0 starter points and everything that changes surrounding it must be one solid mod"*.
**The rule for new work:** a new file, rule or setting gets its line here the same session. Nothing downloaded is ever
edited; everything below is ours and sits on top. Mod names are the folder names in Mod Organizer.

## 1. It Never Gets Old - Core Rules (one big mod)

The game from 0: SPECIAL, skills, ceilings, books, armor as extra health, how tough things are. Rules: `core-rules.md`.

| Piece | What it does | Source here | State |
| --- | --- | --- | --- |
| `It Never Gets Old - Core Rules.esp` | level cap 50, a book teaches 1, 6 skill points per level-up, five perks off the list; 32 books for every skill (FO-030); eight traits changed, the bonus packs' menu gone (FO-029, FO-035) | `tools/core_rules/build_plugin.py`, `books_even.py`, `traits.py` | seen working on the desk; the books too (2026-12-27); the traits wait for a new character |
| `config/TNW_Titans.ini` | Titans' settings as our bridge mod has them, its own armor conditions off, so that rule 14's count (F-721) | made by `tools/core_rules/install_test.py` | seen working on the desk 2026-12-27 |
| `ngo_core_rules.dll`, rules 1 to 12 | start at 0, points per level-up, no tags, ceilings, world points, the two screens, the clinic | `core-rules/ngo_core_rules.cpp` | seen working on the desk; a new character still to be played through |
| rule 13 | armor is extra health | `core-rules/ngo_armor_pool.cpp` | seen working on the desk 2026-12-27 (`core-rules.md` section 26), test profile only |
| rules 14 and 15 | armor conditions, tough helmets, creatures, robots | `core-rules/ngo_toughness.cpp` | seen working on the desk 2026-12-27 (`core-rules.md` section 26), test profile only |
| rules 16 to 18 | a level-up with no perk in reach can be left, the pick waits for the next one (FO-050), Educated's 23 points (FO-040) | `core-rules/ngo_perk_page.cpp` | seen working on the desk 2026-12-27 (`core-rules.md` section 26), test profile only |
| rule 19 | the starter kit, once, on leaving Vault 101 (FO-035) | `core-rules/ngo_starter_kit.cpp` | seen working on the desk 2026-12-27 (`core-rules.md` section 26), test profile only |
| rule 20 | chems, drinks, perks and rewards that protect make every hit smaller, before the armor (FO-031); Datura Hide 3 points for 2 minutes | `core-rules/ngo_chems.cpp`, `tools/core_rules/chems.py` | seen working on the desk 2026-12-27 (`core-rules.md` section 26), test profile only |
| to come | field repair kit (FO-047, FO-049), simple crafting (FO-032) | | |

Needs: xNVSE, TTW 3.4, JIP LN. Works without VR. The plugin goes last in the load order.

## 1a. It Never Gets Old - Mojave Mountains Patch (FO-116)

`It Never Gets Old - Mojave Mountains.esp`, made by `tools/mojave_mountains/build_patch.py`: lets Spifferino's Mojave Mountains sit beside YUPTTW, Tale of Two Wastelands and Vurt's WFO
without undoing them (12 map cells and one world record). With it goes `TTW VR LOD - Objects - Mojave Mountains`, the Mojave's far view made again by xLODGen; that one is made of other
people's models, so it is never shared, only made again. Installed 2026-12-28, not seen in the game yet.

## 2. It Never Gets Old - EVP link

`ngo_evp.dll` (`evp/`): lets our Enhanced VR Presence app see the game and hold the player still while its camera flies
(FO-022). Needs xNVSE, KUPOkinz's TTWVR and the app. Step 1 seen working on the desk.

## 3. VR fit: settings that make other mods right in the headset

Small mods, each a changed copy of one settings file or a few small files, placed above the mod it belongs to.

| Mod | What it does | Needs |
| --- | --- | --- |
| Bridge - TTWVR settings | our VR settings, kept out of his folder | TTWVR |
| Bridge - Titans settings for VR | no screen blood, no camera shake | Titans of The New West |
| Bridge - NV Destruction settings | no view shake | NV Destruction |
| Bridge - NV Combat settings for VR | nothing of NV Combat moves the player's view, aim or body; what it does to other people stays (FO-118). Switched off, not tried yet | NV Combat |
| Bridge - Stewie grabbed weight off | removes a crash while loading (FO-003) | Stewie Tweaks |

## 4. The look of the world

| Mod | What it does | Needs |
| --- | --- | --- |
| Bridge - smooth sky | no rings in the sky at dawn and dusk (FO-012) | Vanilla Plus Tonemapper |
| Bridge - water fades into the far look | no hard line on far water (FO-002) | Nut Water Overhaul |
| TTW VR LOD - Terrain, TTW VR LOD - Objects | the far view, generated for exactly this list; made again when the world mods change | xLODGen and the list as it stands |
| It Never Gets Old - Swaying Trees | the thin branches of the trees move a little, dead trees less (FO-024, FO-097): `tools/sway_trees/` makes the models, `sway-trees/` is `ngo_sway_trees.dll`, which moves only trees near and in view, about 20 at once, and shows every other tree as the original | the mods the trees come from; xNVSE. Since 2026-12-27 all 103 leafy kinds at half the sway, on in both profiles, faster than the first ten were (simulator). Worn by Tefa 2026-12-28: looks much better than still trees, no dips. Since 2026-12-28 evening redone: 159 kinds, bare ones too, pieces that touch move as one, a third fewer draws; installed, not started yet (`modding-notes/2026-12-28b-pieces-that-meet-move-as-one.md`). Runs in the flat game too; to become a standalone mod (FO-107, `docs/standalone-trees-plan.md`) |
| It Never Gets Old - Fast Cores | the game's own thread never stays on one of a processor's small, slow cores (FO-121): `fast-cores/` is `ngo_fast_cores.dll`. Point Lookout 2027-01-02: 81 to 82 pictures a second without, 90.7 with | xNVSE, Windows 10 or newer; only does something with TTWVR 1.3.2h3 (or another mod that chooses a slow core) on an Intel processor with two kinds of core |
| It Never Gets Old - Fresh People List | no crash when you travel away from a place with people near (FO-123): `fresh-people-list/` is `ngo_fresh_list.dll`, it has the VR mod's list of nearby people made for every picture instead of every sixth | xNVSE; only does something with TTWVR 1.3.2h3 |
| It Never Gets Old - No Frame Bridge | OFXR-Bridge stays out of Fallout, so the game draws every picture itself (FO-126): `no-frame-bridge/` is `ngo_no_bridge.dll`. Point Lookout 2027-01-02, bridge on: 45 drawn and 90 shown without, a real 90 with | xNVSE; only does something when OFXR-Bridge is on the PC and switched on |
| It Never Gets Old - Slower Days | one game day lasts 96 real minutes instead of 48, dawn and dusk slower than the rest (FO-103, FO-019): the source is `bridge-mods/Bridge - slower days`, two settings in its ini | nothing; xNVSE and JIP LN NVSE. Clock read right by day, dusk and night 2026-12-27; on in both profiles |
| to come | papers lying on the ground (FO-023) | |

## 5. The list's own face

`TTW VR main menu picture`: Tefa's poster. The menu words in one row and `ngo_menu_right.dll` (`menu-right/`,
`bridge-mods/`, FO-016) are from the first list and are not in this one; kept.

## 6. Ours, never part of the list

| Piece | What it is for |
| --- | --- |
| Bridge desk test - continue on start (`desk-shim/`, `desk-flat-mod/`) | testing at the desk without a headset |
| fnvmcp engine companion (HUNK2's, not ours) | the live connector |
| profile `TTW VR - MCP` | the test profile with both of these in |
| `tools/` | the readers, builders and checks |
| NV Combat Animations, NV Workshop pieces (`tools/fo4_mods/`) | made on this PC from Tefa's own Fallout 4: never shared, everybody makes their own |

## Packing

Every mod in sections 1 to 5 is marked so that Wabbajack carries it inside the list (`tools/wabbajack_mark_ours.py`). A new mod of
ours needs a line there too.
