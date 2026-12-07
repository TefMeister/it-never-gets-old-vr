# It Never Gets Old VR: what every mod does

**Checked 2026-12-08 against Begin Again 6.1.0's own Wabbajack file** (the list ours was forked from): of the 606 linked rows, 592 link exactly the Nexus page Begin Again downloads that mod from. 11 could not be compared by name: our renamed copies of Begin Again's own packs ("It Never Gets Old VR ..." = "Begin Again ...", Nexus 79547), four armor entries Begin Again lists without files, and Nail Gun Retexture (rebuilt by patches). The other 3 (PipBoyOn Node Fixes, Grenade Launcher - 3rd person bug fix, Shishkebab HD Retextures) are not downloaded by Begin Again at all: Wabbajack rebuilds them by patching game or other files, so it has no page to compare; our links are the mods' own pages. Five rows that had no link got the source Begin Again uses (FNV4GB, MCM, Vanilla UI Plus, Lucky 38 Mojave View LOD plugin, TTW Missing Load Screens); the rest are tools (GECK) or the list's own merges and configs. `[verified-numerically 2026-12-08]`

One plain line per mod, in Mod Organizer's order, written 2026-12-06 from each mod's own Nexus page. **Rung** = the first VR test step (rung) that switches the mod on: 1 = TTW + the VR mod + the bare essentials, 8c = the whole list. "off in VR" = on in the flat list, kept off in VR on purpose.

621 mods from the list itself, plus TTWVR and our own add-ons.

## Ours and the VR mod (at the top of every VR rung)

| Mod | Rung | What it does |
| --- | --- | --- |
| Bridge - Stewie grabbed weight off | 1 | OURS: switches off one Stewie's Tweaks option (grabbed items counting toward weight). Cures the rung 5+ start crash (FO-003). |
| TTWVR 1.0.0 | 1 | TTWVR 1.0.0 by KUPOkinz: the VR mod itself. Turns the whole game into VR (one add-on file). Kept at the very top so it wins every clash. |
| Bridge - It Never Gets Old main menu | 1 | OURS: Tefa's poster as the main-menu picture and a silent main menu (FO-015, FO-011). |
| Bridge - It Never Gets Old main menu layout | 5 | OURS: the main-menu row along the bottom, our font, and our small plugin that makes Right work on the row (FO-016). |

Our add-ons that are only in test profiles so far (not yet in the rungs):

| Mod | Where | What it does |
| --- | --- | --- |
| Bridge - smooth sky | tests V and Y, VR and flat | Fine grain added in a copy of the tonemapper shader so the sky's rings at dawn and dusk turn into a smooth fade (FO-012). |
| Bridge - smooth sky (strong) | flat test V | The 2.5-strength copy Tefa called "a whole lot better" in flat; the plain one above was then rebuilt at that strength. |
| Bridge - water fades into the far look | test Y, VR and flat | The near water fades into the far water's look before the border, so the hard line through lakes is gone; also closes the black hairline (FO-002). |
| Bridge - water joins at the border | flat test X | An earlier try at the same water line (kept, not used). |
| Bridge - slower days | test Y and T | The clock runs 30 % slower, dawn and dusk slower again (FO-019). |
| Bridge - picture test DLSS off 150 | off | A one-off picture test (no upscaler, 150 %). Proved DLSS Quality looks better. Kept off. |
| Bridge desk test - ... | simulator only | Eight helpers for Claude's tests on the pretend headset (load the save by itself, measure water and sky). Never in a profile Tefa plays. |

## Put Tale Of Two Wastelands Mod Here (1)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 1 | [NoDelete] TTW 3.4 | 1 | Tale of Two Wastelands itself: Fallout 3 and New Vegas joined into one game. |

## Utilities (39)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 2 | [NVSE](https://www.nexusmods.com/newvegas/mods/67883) | 1 | The script extender: lets mods do far more than the game allows. Almost everything below needs it. |
| 3 | [FNV4GB](https://www.nexusmods.com/newvegas/mods/62552) | 1 | Lets the game use more than 2 GB of memory, so a big list does not run out and crash. |
| 4 | [AnhNVSE](https://www.nexusmods.com/newvegas/mods/74012) | 1 | Adds extra scripting commands other mods use. |
| 5 | [Climate Control NVSE](https://www.nexusmods.com/newvegas/mods/77205) | 2 | Fixes weather not changing while indoors; tools for weather mods. |
| 6 | [Shader Loader - NVSE](https://www.nexusmods.com/newvegas/mods/87814) | 2 | Loads replacement shaders (the little programs that draw light and surfaces) for other mods. |
| 7 | [Console Paste Support](https://www.nexusmods.com/newvegas/mods/65906) | 1 | Copy and paste in the console (Ctrl+V / Ctrl+C). |
| 8 | [SUP NVSE](https://www.nexusmods.com/newvegas/mods/73160) | 1 | Extra scripting commands other mods use. |
| 9 | [JIP LN NVSE Plugin](https://www.nexusmods.com/newvegas/mods/58277) | 1 | The biggest extra-scripting pack (900+ commands); dozens of mods below need it. |
| 10 | [JIP LN Settings INI](https://www.nexusmods.com/newvegas/mods/58277) | 1 | The settings file for the pack above. |
| 11 | [FNV Mod Limit Fix](https://www.nexusmods.com/newvegas/mods/68714) | 1 | Lifts the limit on how many mod files the game can open at once. |
| 12 | [JohnnyGuitar NVSE](https://www.nexusmods.com/newvegas/mods/66927) | 1 | Extra scripting commands, plus small engine fixes. |
| 13 | [hNVSE](https://www.nexusmods.com/newvegas/mods/85748) | 2 | Extra scripting commands other mods use. |
| 14 | [kNVSE](https://www.nexusmods.com/newvegas/mods/71336) | 1 | Lets weapons and characters use their own animations without overwriting each other. |
| 15 | [NVTF - New Vegas Tick Fix](https://www.nexusmods.com/newvegas/mods/66537) | 1 | Fixes the game's timing and stutter, makes high frame rates safe, speeds up loading. |
| 16 | [ROOGNVSE Plugin](https://www.nexusmods.com/newvegas/mods/77415) | 1 | Tale of Two Wastelands' own helper (karma titles and similar). |
| 17 | [ShowOff NVSE Plugin](https://www.nexusmods.com/newvegas/mods/72541) | 1 | Extra scripting commands and small engine tweaks. |
| 18 | [ShowOff NVSE Plugin INI](https://www.nexusmods.com/newvegas/mods/72541) | 1 | The settings file for the one above. |
| 19 | [UIO - User Interface Organizer](https://www.nexusmods.com/newvegas/mods/57174) | 1 | Keeps all the extra screen widgets from different mods working together. |
| 20 | [MCM](https://www.nexusmods.com/newvegas/mods/42507) | 2 | Mod Configuration Menu: a settings page in the pause menu for every mod. |
| 21 | [MCM Extender](https://www.nexusmods.com/newvegas/mods/93642) | 2 | Makes the settings pages above richer and easier to use. |
| 22 | [lStewieAl's Tweaks and Engine Fixes](https://www.nexusmods.com/newvegas/mods/66347) | 1 | A huge pack of engine fixes and comfort tweaks, each switchable in a settings file. (Our crash fix switches one of its options off.) |
| 23 | [lStewieAl's Engine Optimizations](https://www.nexusmods.com/newvegas/mods/80993) | 1 | Rewrites over a thousand engine parts to run faster and load and save quicker. |
| 24 | [ISControl](https://www.nexusmods.com/newvegas/mods/75417) | 2 | Lets new weapon animations work without patching each weapon by hand. |
| 25 | [HIPControl](https://www.nexusmods.com/newvegas/mods/81967) | 2 | Lets you move where the gun sits on screen when not aiming (flat-screen thing). |
| 26 | [LOD Flicker Fix - NVSE](https://www.nexusmods.com/newvegas/mods/91705) | 2 | Stops far-away land and buildings flickering. In VR this is the one that smudges far views and bushes (FO-001). |
| 27 | [Depth Resolve - NVSE](https://www.nexusmods.com/newvegas/mods/93991) | 2 | Makes the depth picture more precise so far things sort correctly (needs the one above). |
| 28 | [Vanilla Plus Particles](https://www.nexusmods.com/newvegas/mods/94073) | 2 | Better-looking smoke, fire and sparks. |
| 29 | [Vanilla Plus Skin](https://www.nexusmods.com/newvegas/mods/93408) | 2 | Better-looking skin (light shines through it a little). |
| 30 | [Cell Offset Generator - NVSE](https://www.nexusmods.com/newvegas/mods/92182) | 2 | Speeds up how the game loads world areas. |
| 31 | [OneTweak but Really Updated](https://www.nexusmods.com/newvegas/mods/79211) | 1 | Windowed-fullscreen, and stops the "not responding" during loading. |
| 32 | [Controller Support NVSE](https://www.nexusmods.com/newvegas/mods/71894) | 1 | Lets a gamepad's buttons count as keys for mods. |
| 33 | [Yvile's Crash Logger](https://www.nexusmods.com/newvegas/mods/82540) | 1 | Writes a readable crash report when the game crashes. |
| 34 | [Base Object Swapper](https://www.nexusmods.com/newvegas/mods/83934) | 2 | Lets mods swap one object for another without editing the world. |
| 35 | [Bullet feed framework](https://www.nexusmods.com/newvegas/mods/91831) | 2 | Framework for guns that visibly feed bullets. |
| 36 | [EGT Files](https://www.nexusmods.com/newvegas/mods/71577) | 2 | Removes odd colour tints on character faces. |
| 37 | [KEYWORDS](https://www.nexusmods.com/newvegas/mods/83088) | 2 | Lets mods tag items with labels other mods can read. |
| 38 | GECK_NVE_v | 6 | Mod-making tool (GECK) support files; does nothing in play. |
| 39 | Geck Extender | 6 | Mod-making tool add-on; does nothing in play. |
| 40 | GECK Extender INI | 6 | Settings for the tool above; does nothing in play. |

## Bugfixes & Qol (41)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 41 | YUPTTW | 1 | The big unofficial bug-fix patch, Tale of Two Wastelands version. |
| 42 | [Fog-based Object Culling](https://www.nexusmods.com/newvegas/mods/79516) | 2 | Skips drawing things hidden in the fog: faster. |
| 43 | [Performance Of The Titans](https://www.nexusmods.com/newvegas/mods/89069) | 2 | Faster busy places by tidying hundreds of placed objects. |
| 44 | [PerformanceOfTheTitans - TTW Patch](https://www.nexusmods.com/newvegas/mods/78465) | 2 | Makes the one above fit Tale of Two Wastelands. |
| 45 | [Performance for the People - Exterior Occlusion Additions](https://www.nexusmods.com/newvegas/mods/80922) | 2 | Hides land you cannot see from inside towns: faster. |
| 46 | [Fallout Alpha Rendering Tweaks - NVSE](https://www.nexusmods.com/newvegas/mods/80316) | 2 | Fixes see-through things (leaves, fences, glass) drawing wrong. |
| 47 | [LOD Fixes and Improvements - NVSE](https://www.nexusmods.com/newvegas/mods/84171) | 2 | Removes size limits on far-away land and objects; fixes holes in the distance. |
| 48 | [Viewmodel Shake Fix - NVSE](https://www.nexusmods.com/newvegas/mods/84443) | 2 | Stops the gun in your hands shaking when far from the map's centre. |
| 49 | [Viewmodel Shading Fix - NVSE](https://www.nexusmods.com/newvegas/mods/84781) | 2 | Fixes wrong lighting on the gun in your hands. |
| 50 | [zlib Updated - NVSE](https://www.nexusmods.com/newvegas/mods/85267) | 2 | Faster unpacking of game data: shorter loads. |
| 51 | [Auto-Save Manager](https://www.nexusmods.com/newvegas/mods/67248) | 2 | Fixes autosave crashes, adds timed saves and more save slots. |
| 52 | [VATS Lag Fix](https://www.nexusmods.com/newvegas/mods/84823) | 1 | Removes a 2-second wait in VATS. |
| 53 | [Slideshow FOV Fix](https://www.nexusmods.com/newvegas/mods/87119) | 2 | Keeps your field of view after the intro slideshows. |
| 54 | [Navmesh Overhaul](https://www.nexusmods.com/newvegas/mods/81003) | 2 | Fixes characters walking into walls or getting stuck (their paths). |
| 55 | [Depth of Field Fix - NVSE](https://www.nexusmods.com/newvegas/mods/81200) | 2 | Stops depth of field blurring your own gun. |
| 56 | [Muzzle Flash Light Fix - NVSE](https://www.nexusmods.com/newvegas/mods/81201) | 2 | Turns off muzzle-flash light that was left on after shooting. |
| 57 | [Exterior Emittance Fix - NVSE](https://www.nexusmods.com/newvegas/mods/80443) | 2 | Stops outdoor light colours snapping when you look around. |
| 58 | [Faster Sleep Wait](https://www.nexusmods.com/newvegas/mods/66785) | 2 | Shorter waiting when you sleep or wait. |
| 59 | [High Resolution Water Fog - Water Aliasing Fix](https://www.nexusmods.com/newvegas/mods/78400) | 2 | Sharper water depth (less jagged shore edges). |
| 60 | [Combat Lag Fix (NVSE)](https://www.nexusmods.com/newvegas/mods/71973) | 1 | Removes lag from the enemy health bar. |
| 61 | [Tweaks for TTW](https://www.nexusmods.com/newvegas/mods/77934) | 2 | Small fixes and tweaks for Tale of Two Wastelands. |
| 62 | [Stop Barking At Me. TTW](https://www.nexusmods.com/newvegas/mods/76807) | 2 | Fewer repeated comments from passing characters. |
| 63 | [ActorCause Save Bloat Fix](https://www.nexusmods.com/newvegas/mods/80666) | 1 | Keeps save files from bloating. |
| 64 | [Better Caravan](https://www.nexusmods.com/newvegas/mods/81002) | 2 | Better Caravan card game. |
| 65 | [McCarran Field Sign Lit All Night](https://www.nexusmods.com/newvegas/mods/81693) | 2 | McCarran's sign stays lit all night. |
| 66 | [Dead Money - Sierra Madre Vending Machine Glowing Codes](https://www.nexusmods.com/newvegas/mods/84080) | 2 | Sierra Madre vending codes glow, easier to read. |
| 67 | [skinned mesh improvement mod](https://www.nexusmods.com/newvegas/mods/82042) | 2 | Lighter character meshes: faster. |
| 68 | [Female Pipboy Fixed - Ultimate Edition](https://www.nexusmods.com/newvegas/mods/87642) | 2 | Fixes the female Pip-Boy arm. |
| 69 | [Blood Decal Flashing Fix](https://www.nexusmods.com/newvegas/mods/87830) | 2 | Stops blood splats flashing. |
| 70 | [Placement Fixes TTW](https://www.nexusmods.com/newvegas/mods/90593) | 2 | Fixes hundreds of floating or clipping objects. |
| 71 | [Audio Region Fix - NVSE](https://www.nexusmods.com/newvegas/mods/91241) | 2 | Fixes time-of-day sounds in some areas. |
| 72 | [Gas Trap Performance Fix](https://www.nexusmods.com/newvegas/mods/88587) | 2 | Removes lag in rooms with many gas traps. |
| 73 | [Slow Motion Physics Fix NVSE](https://www.nexusmods.com/newvegas/mods/94865) | 2 | Stops objects jittering in slow motion. |
| 74 | [Extra Goodies - TTW](https://www.nexusmods.com/newvegas/mods/91038) | 2 | Patches for "Goodies" (below) with Tale of Two Wastelands. |
| 75 | [Goodies](https://www.nexusmods.com/newvegas/mods/91028) | 2 | "Goodies": many small additions that should have been in the game. |
| 76 | [Goodies - TTW](https://www.nexusmods.com/newvegas/mods/91038) | 2 | Patch: Goodies with Tale of Two Wastelands. |
| 77 | [Goodies - Root N' Loot Patch](https://www.nexusmods.com/newvegas/mods/77674) | 2 | Patch: Goodies with Root N' Loot. |
| 78 | [Collision Sphere Hider NVSE](https://www.nexusmods.com/newvegas/mods/95387) | 2 | Hides a rare stray collision ball showing up as an object. |
| 79 | [Consistent Spread - Firearms Accuracy and Wobble Fix](https://www.nexusmods.com/newvegas/mods/77974) | 2 | Guns hit where you aim more consistently (less random wobble). |
| 80 | [Fast VATS Cameras](https://www.nexusmods.com/newvegas/mods/96977) | 2 | Faster VATS and kill cameras. |
| 81 | [Armor Damage Fix](https://www.nexusmods.com/newvegas/mods/97255) | 2 | Armour wears down consistently. |

## User Interface (82)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 82 | [Faster Start Menu](https://www.nexusmods.com/newvegas/mods/67811) | 5 | Main menu appears 2 seconds sooner. |
| 83 | [MAPMO - Main and Pause Menus Overhaul](https://www.nexusmods.com/newvegas/mods/74365) | 5 | Main and pause menu overhaul (fonts, layout, options). Our menu look builds on it. |
| 84 | [Basic Console Autocomplete](https://www.nexusmods.com/newvegas/mods/82098) | 5 | Tab-complete in the console. |
| 85 | [Vanilla UI Plus (New Vegas)](https://github.com/Qolore7/the-sands/releases) | 5 | Cleaner, readable menus and Pip-Boy screens (the base the other menu mods build on). |
| 86 | [Vanilla UI Plus - Max Carry Weight Patch](https://www.nexusmods.com/newvegas/mods/74798) | 5 | Shows max carry weight in the menus above. |
| 87 | [VUIPlus - Dialog Background Add-on](https://www.nexusmods.com/newvegas/mods/85804) | 5 | A dark backing behind dialogue text. |
| 88 | [UI Improvements](https://www.nexusmods.com/newvegas/mods/96240) | 5 | Menu comfort: more detail on stats, sorting, small conveniences. |
| 89 | [Reinvented the (Companion) Wheel](https://www.nexusmods.com/newvegas/mods/89902) | 5 | New icons for the companion wheel. |
| 90 | [Assorted UI Textures](https://www.nexusmods.com/newvegas/mods/88478) | 5 | Sharper menu textures. |
| 91 | [Clean Vanilla Hud](https://www.nexusmods.com/newvegas/mods/70001) | 5 | Cleaner on-screen info (HUD) in the original style. |
| 92 | [Clean Vanilla HUD - Fallout 3 Style Patch Redone](https://www.nexusmods.com/newvegas/mods/89081) | 5 | Fallout 3 style for the HUD above. |
| 93 | [Fallout 76 Loading Menu](https://www.nexusmods.com/newvegas/mods/85663) | 5 | Loading screens styled like Fallout 76. |
| 94 | [Simple Loadwheels](https://www.nexusmods.com/newvegas/mods/78974) | 5 | Nicer loading wheels. |
| 95 | [Vanilla Fonts Revisited](https://www.nexusmods.com/newvegas/mods/85136) | 5 | Sharper versions of the game's own fonts. |
| 96 | [Local Map Overhaul](https://www.nexusmods.com/newvegas/mods/88533) | 5 | A local map showing people, items and things to use. |
| 97 | [TTW Map Markers Lite](https://www.nexusmods.com/newvegas/mods/91690) | 5 | Fewer, cleaner map markers. |
| 98 | [Consumables Widget](https://www.nexusmods.com/newvegas/mods/91698) | 5 | Shows how long food and chem effects last. |
| 99 | [Sleep Wait Hardcore Needs](https://www.nexusmods.com/newvegas/mods/85148) | 5 | The sleep/wait menu shows hunger, thirst and sleep. |
| 100 | [Compass Height Indicator](https://www.nexusmods.com/newvegas/mods/67068) | 5 | Compass shows if someone is above or below you. |
| 101 | [Vault Boy Paper Doll](https://www.nexusmods.com/newvegas/mods/76966) | 5 | The classic Vault Boy body picture for injuries. |
| 102 | [Instant and Faster Pipboy (No Stutter)](https://www.nexusmods.com/newvegas/mods/85294) | 5 | Pip-Boy opens instantly, no stutter. |
| 103 | [Weapon Hotkey Icons](https://www.nexusmods.com/newvegas/mods/83476) | 5 | Pictures of the actual weapon on hotkeys. |
| 104 | [Simple Maps - TTW](https://www.nexusmods.com/newvegas/mods/83902) | 5 | Sharper world maps for both games. |
| 105 | [Consistent Pip-Boy Icons v5 - Framework Plugin](https://www.nexusmods.com/newvegas/mods/83432) | 5 | Base for the icon mods below. |
| 106 | [Consistent Pip-Boy Icons v4](https://www.nexusmods.com/newvegas/mods/65046) | 5 | Redrawn icons for over 3,600 items. |
| 107 | [Consistent Pip-Boy Icons v4 Addon](https://www.nexusmods.com/newvegas/mods/65046) | 5 | Add-on for the icons above. |
| 108 | [Consistent Pip-Boy Icons v5 - Items](https://www.nexusmods.com/newvegas/mods/82074) | 5 | Item icons, newer version. |
| 109 | [Consistent Pip-Boy Icons v5 - Weapons](https://www.nexusmods.com/newvegas/mods/82740) | 5 | Weapon icons. |
| 110 | [Consistent Pip-Boy Icons v5 - Apparel](https://www.nexusmods.com/newvegas/mods/83248) | 5 | Clothing and armour icons. |
| 111 | [Consistent Pip-Boy Icons v5 - DLC's Items](https://www.nexusmods.com/newvegas/mods/83629) | 5 | DLC item icons. |
| 112 | [Consistent Pip-Boy Icons v5 - Reputation](https://www.nexusmods.com/newvegas/mods/83840) | 5 | Reputation icons. |
| 113 | [Consistent Pip-Boy Icons v5 - Extension](https://www.nexusmods.com/newvegas/mods/83639) | 5 | Icons for things that had none. |
| 114 | [Consistent Pip-Boy Icons v5 - Vault Girl Extension](https://www.nexusmods.com/newvegas/mods/84838) | 5 | Vault Girl icons when playing a woman. |
| 115 | [Consistent Pip-Boy Icons v5 - Addendumb](https://www.nexusmods.com/newvegas/mods/85024) | 5 | 43 more icons. |
| 116 | [Consistent Pip-Boy Icons v5 - Stats (and Some Perks)](https://www.nexusmods.com/newvegas/mods/86122) | 5 | Stats, skills and some perk icons. |
| 117 | [Consistent Pip-Boy Icons v5 - Dynamicon](https://www.nexusmods.com/newvegas/mods/85411) | 5 | Icons for clothes that lacked proper ones. |
| 118 | [Consistent Pip-Boy Icons v5 - Perks](https://www.nexusmods.com/newvegas/mods/94343) | 5 | Perk icons (part of the set so far). |
| 119 | [Consistent Addon Icons v5 - Challenges](https://www.nexusmods.com/newvegas/mods/94875) | 5 | Icons for challenges and perks that had none. |
| 120 | [TTW Goodies](https://www.nexusmods.com/newvegas/mods/83603) | 5 | Icon patches for Tale of Two Wastelands items. |
| 121 | [TTW - Trait Menu Change](https://www.nexusmods.com/newvegas/mods/77418) | 5 | Tale of Two Wastelands trait menu change. |
| 122 | [My Mommie Says I'm Special](https://www.nexusmods.com/newvegas/mods/85858) | 5 | Redrawn "You're SPECIAL" book at the start. |
| 123 | [Map Marker Icons](https://www.nexusmods.com/newvegas/mods/83575) | 5 | Redrawn map marker icons. |
| 124 | [3D Grenade Indicator](https://www.nexusmods.com/newvegas/mods/86243) | 5 | Shows where a grenade landed, its blast area and fuse. |
| 125 | [Faction Armor Indicator - ESPless](https://www.nexusmods.com/newvegas/mods/93904) | 5 | Shows when you are wearing a faction disguise. |
| 126 | [Pop-Up Message Icons](https://www.nexusmods.com/newvegas/mods/76516) | 5 | Redrawn Vault Boy pop-up heads. |
| 127 | [Vanilla Loading Screens HD](https://www.nexusmods.com/newvegas/mods/63222) | 5 | Sharper loading-screen pictures. |
| 128 | [TTW Consistent Loading Screens (New Vegas Edition)](https://www.nexusmods.com/newvegas/mods/94850) | 5 | Matching loading screens for the Fallout 3 side. |
| 129 | [TTW Missing Load Screens](https://www.nexusmods.com/newvegas/mods/63222) | 5 | Loading screens Tale of Two Wastelands was missing. |
| 130 | [High Resolution Screens](https://www.nexusmods.com/newvegas/mods/77989) | 5 | Pip-Boy, terminals and character screens drawn at full screen sharpness instead of 1280x720. |
| 131 | [High Res Local Maps](https://www.nexusmods.com/newvegas/mods/77963) | 5 | Sharper local maps. |
| 132 | It Never Gets Old VR Main Menu | 5 | The list's own main-menu picture and look (the list author's, renamed to our list's name). |
| 133 | [Modern Night Vision](https://www.nexusmods.com/newvegas/mods/84991) | 5 | Night vision and thermal modes for power-armour helmets. |
| 134 | [Sneak Vignette - ESPless](https://www.nexusmods.com/newvegas/mods/84802) | 5 | Screen darkens at the edges while sneaking (a screen effect: a candidate to switch off in VR). |
| 135 | [Drowning Visuals](https://www.nexusmods.com/newvegas/mods/84841) | 5 | Screen effect while holding your breath underwater (a candidate to switch off in VR). |
| 136 | [PSRO - Peripheral Scope Reticle Overhaul](https://www.nexusmods.com/newvegas/mods/71781) | 5 | New scope crosshairs, no black borders round the scope. |
| 137 | [PSRO - Gun and Friends Patch](https://www.nexusmods.com/newvegas/mods/91588) | 5 | Patch: scope crosshairs for more weapons. |
| 138 | [PSRO - Peripheral Depth Blur](https://www.nexusmods.com/newvegas/mods/71781) | 5 | Blur round the scope's edge (a screen effect: candidate to switch off in VR). |
| 139 | [PSRO - Scope Scissoring Remover](https://www.nexusmods.com/newvegas/mods/71781) | 5 | Removes the scope's cut-out edge. |
| 140 | [PSRO - Gesundheit Edition](https://www.nexusmods.com/newvegas/mods/91588) | 5 | Patch: scope crosshairs for another weapon pack. |
| 141 | [Improved Console (NVSE)](https://www.nexusmods.com/newvegas/mods/70801) | 1 | A better console: longer history, scrolling, copy. |
| 142 | [JIP Improved Recipe Menu](https://www.nexusmods.com/newvegas/mods/59638) | 5 | A better crafting menu. |
| 143 | [yUI - User Ynterface](https://www.nexusmods.com/newvegas/mods/74357) | 5 | Fixes menu bugs and adds menu features; base for the sorting mods below. |
| 144 | [ySI - Sorting Ycons](https://www.nexusmods.com/newvegas/mods/74358) | 5 | Sorts the inventory into categories with icons. |
| 145 | [ySI - Categories Fixes](https://www.nexusmods.com/newvegas/mods/89864) | 5 | Fixes wrong categories in the sorting above. |
| 146 | [ySI - Assorted Fixes](https://www.nexusmods.com/newvegas/mods/86715) | 5 | Fixes small bugs in the sorting above (controller users included). |
| 147 | [ySI - Additional Icons](https://www.nexusmods.com/newvegas/mods/92324) | 5 | More icons for the sorting above. |
| 148 | [ySI - Recipe Menu Support](https://www.nexusmods.com/newvegas/mods/95988) | 5 | Sorting icons in the crafting menu. |
| 149 | [ySI Sorting - Extended NV-TTW](https://www.nexusmods.com/newvegas/mods/84352) | 5 | More sorting categories, Tale of Two Wastelands patch. |
| 150 | [Pip-Boy UI Tweaks](https://www.nexusmods.com/newvegas/mods/85343) | 5 | Pip-Boy shows crit chance, skill needed and more. |
| 151 | [Pip-Boy Light Indicator](https://www.nexusmods.com/newvegas/mods/93484) | 5 | Shows when the Pip-Boy light is on. |
| 152 | [Pipboy Holo Panel ESPless](https://www.nexusmods.com/newvegas/mods/86483) | 5 | Replaces the Pip-Boy with a light holographic panel (flat-game look; TTWVR has its own Wrist-Boy). |
| 153 | [Character Preset Menu](https://www.nexusmods.com/newvegas/mods/72789) | 5 | Save and load your character's face designs. |
| 154 | [Character Preset Menu - Preset Collection](https://www.nexusmods.com/newvegas/mods/76866) | 5 | Ready-made character faces. |
| 155 | [Character Preset Menu - My Personal Presets](https://www.nexusmods.com/newvegas/mods/75949) | 5 | More ready-made character faces. |
| 156 | [WASD Menu Controls](https://www.nexusmods.com/newvegas/mods/81717) | 5 | WASD keys move in menus, Tab goes back. |
| 157 | [Menu Search](https://www.nexusmods.com/newvegas/mods/81743) | 5 | Ctrl+F search in the Pip-Boy, containers, trading and save lists. |
| 158 | [Smooth Notifications](https://www.nexusmods.com/newvegas/mods/90928) | 5 | Smoother corner notifications. |
| 159 | [Condition Meter Icons](https://www.nexusmods.com/newvegas/mods/91552) | 5 | Small icons next to the body-condition bars. |
| 160 | [Height Indicator Tweaks](https://www.nexusmods.com/newvegas/mods/77674) | 5 | Tweaks to the compass height indicator. |
| 161 | [Enhanced FOV (ESP Version)](https://www.nexusmods.com/newvegas/mods/92406) | 5 | Better field of view when aiming (flat-screen thing; VR sets its own view). |
| 162 | [Contextual HUD Redone](https://www.nexusmods.com/newvegas/mods/94497) | 5 | Hides on-screen info until it is needed. |
| 163 | [Enhanced Console Autocomplete](https://www.nexusmods.com/newvegas/mods/95031) | 5 | Smarter tab-complete in the console. |

## Skeleton & Animation (38)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 164 | [Enhanced Movement](https://www.nexusmods.com/newvegas/mods/85459) | 8a | All-in-one movement: lean, slide, sprint and more. One of the two that make TTWVR's camera complain (FO-006). |
| 165 | [Aim Transition Patch (NVSE)](https://www.nexusmods.com/newvegas/mods/70974) | 8a | Smoother aiming in third person. |
| 166 | [3rd Person Animation Fixpack](https://www.nexusmods.com/newvegas/mods/85198) | 8a | Fixes many third-person animation glitches. |
| 167 | [Diagonal movement](https://www.nexusmods.com/newvegas/mods/64333) | 8a | Diagonal walking animations. |
| 168 | [360 Movement](https://www.nexusmods.com/newvegas/mods/71940) | off in VR | Walk in any direction in third person. OFF in VR (it popped up a box on rung 8: FO-006). |
| 169 | [3rd Person Animation Fixpack - 360 Movement patch](https://www.nexusmods.com/newvegas/mods/85198) | off in VR | Patch for the two above. OFF in VR, like 360 Movement. |
| 170 | [Smooth True Iron Sights Camera](https://www.nexusmods.com/newvegas/mods/69074) | 8a | Iron sights ease in instead of snapping (flat-screen camera). |
| 171 | [Third Person Aim Fix](https://www.nexusmods.com/newvegas/mods/96007) | 8a | Third-person shots go where the crosshair is. |
| 172 | [B42 Weapon Inertia](https://www.nexusmods.com/newvegas/mods/64335) | 8a | Your gun lags a little behind your turning (flat-screen feel). |
| 173 | [B42 Loot](https://www.nexusmods.com/newvegas/mods/82369) | 8a | You see your hand grab items you pick up. |
| 174 | [B42 Inject](https://www.nexusmods.com/newvegas/mods/80437) | 8a | Animations for using chems, food and stimpaks. |
| 175 | [B42 Interact - Animated Items and Interactions Framework - ESPless](https://www.nexusmods.com/newvegas/mods/83119) | 8a | Animations for pressing buttons, opening doors and so on. |
| 176 | [Hit - B42 Interact Animation Pack](https://www.nexusmods.com/newvegas/mods/83096) | 8a | More animations for the one above (quest items). |
| 177 | [B42 Recoil](https://www.nexusmods.com/newvegas/mods/90536) | 8a | New gun kick when firing. |
| 178 | [NVCS Vanilla Weights](https://www.nexusmods.com/newvegas/mods/68776) | 8a | The player's skeleton for many animation mods. The other one that makes TTWVR's camera complain (FO-006). |
| 179 | [Auto Activate Invisible Doors](https://www.nexusmods.com/newvegas/mods/80650) | 8a | Cave doors and similar open by themselves when you walk up. |
| 180 | [kNVSE Fixpack](https://www.nexusmods.com/newvegas/mods/88243) | 8a | Fixes for the new animation system. |
| 181 | [Vanilla Weapon Scale Fix](https://www.nexusmods.com/newvegas/mods/83245) | 8a | Fixes gun size in the old animations. |
| 182 | [New Vegas Animation overhaul - Guns](https://www.nexusmods.com/newvegas/mods/86354) | 8a | New animations for guns. |
| 183 | [New Vegas Animation Overhaul - Melee](https://www.nexusmods.com/newvegas/mods/88830) | 8a | New animations for melee weapons. |
| 184 | [New Vegas Animation Overhaul Guns - Hotfixes](https://www.nexusmods.com/newvegas/mods/86354) | 8a | Fixes for the gun animations above. |
| 185 | [New Vegas Animation Overhaul (NVAO) - rockvisions](https://www.nexusmods.com/newvegas/mods/94507) | 8a | More new gun animations. |
| 186 | [FNV Clean Animations - 12.7mm Submachine Gun](https://www.nexusmods.com/newvegas/mods/79670) | 8a | New animations: 12.7mm SMG. |
| 187 | [Dri - WAP 12.7mm Pistol](https://www.nexusmods.com/newvegas/mods/92738) | 8a | New animations: 12.7mm pistol. |
| 188 | [Dri - P6 - Chinese Assault Rifles (kNVSE)](https://www.nexusmods.com/newvegas/mods/97096) | 8a | New animations: Chinese assault rifles. |
| 189 | [FNV Clean Animations - Throwing Weapons Pack](https://www.nexusmods.com/newvegas/mods/91374) | 8a | New animations: throwing weapons. |
| 190 | [FNV Clean Animations - Red Glare](https://www.nexusmods.com/newvegas/mods/92261) | 8a | New animations: Red Glare. |
| 191 | [ETJ Caravan Shotguns](https://www.nexusmods.com/newvegas/mods/77492) | 8a | New animations: Caravan shotgun. |
| 192 | [John BB Gun Animations](https://www.nexusmods.com/newvegas/mods/95795) | 8a | New animations: BB gun. |
| 193 | [John Dart Gun Animations](https://www.nexusmods.com/newvegas/mods/95245) | 8a | New animations: dart gun. |
| 194 | [John SMMG Animations](https://www.nexusmods.com/newvegas/mods/95221) | 8a | New animations: submachine gun. |
| 195 | [Hit - Codac R9000 Anim Set](https://www.nexusmods.com/newvegas/mods/81170) | 8a | Animations for the quest camera. |
| 196 | [Hit - Weighty Deathclaws](https://www.nexusmods.com/newvegas/mods/91358) | 8a | Deathclaws move heavier, like in the newer games. |
| 197 | [Quick Scope Anims](https://www.nexusmods.com/newvegas/mods/66347) | 8a | Quicker scope-in animations. |
| 198 | [Enhanced Locomotion](https://www.nexusmods.com/newvegas/mods/88446) | 8a | New walking, running and jumping animations. |
| 199 | [B42 Loot Patch](https://www.nexusmods.com/newvegas/mods/88830) | 8a | Patch: the grab-items mod with the new melee animations. |
| 200 | [Ed-E Sneak Animations](https://www.nexusmods.com/newvegas/mods/94901) | 8a | ED-E sneaks low with you. |
| 201 | [Dog Sneak Animations](https://www.nexusmods.com/newvegas/mods/96002) | 8a | Dogs sneak with you. |

## Actor Appearance (45)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 202 | [FaceGen Tint Fixes for TTW](https://www.nexusmods.com/newvegas/mods/71577) | 6 | Removes odd colour tints on faces (Tale of Two Wastelands). |
| 203 | [TTW NPC Overhaul](https://www.nexusmods.com/newvegas/mods/79809) | 6 | Better-looking people across both games. |
| 204 | [HD teeth 3.0](https://www.nexusmods.com/newvegas/mods/53695) | 6 | Better teeth, eyelashes and eyebrows. |
| 205 | [Vanilla Hair Retextured NV](https://www.nexusmods.com/newvegas/mods/71466) | 6 | Sharper vanilla hair. |
| 206 | [Marginally Less Bald 'Frazzled' Hairstyle](https://www.nexusmods.com/newvegas/mods/88760) | 6 | Fixes one hairstyle's big forehead. |
| 207 | [Hair Transparency Multisampling Fix](https://www.nexusmods.com/newvegas/mods/96361) | 6 | Fixes see-through hair bugs. |
| 208 | [Unladylike Hair Tweak](https://www.nexusmods.com/newvegas/mods/67328) | 6 | Small hair fix. |
| 209 | [Mo'Hair - Vanilla Haircuts Expansion](https://www.nexusmods.com/newvegas/mods/78553) | 6 | More hairstyles. |
| 210 | [New Vegas Haircut](https://www.nexusmods.com/newvegas/mods/74956) | 6 | One new haircut. |
| 211 | [Windows To The Soul - Full Vanilla Eye Retexture](https://www.nexusmods.com/newvegas/mods/79906) | 6 | Better eyes. |
| 212 | [Fallout Texture Overhaul - Robots - Sentry bot](https://www.nexusmods.com/newvegas/mods/86606) | 6 | Sharper Sentry bots. |
| 213 | [Fallout Texture Overhaul - Robots - Mister Gutsy](https://www.nexusmods.com/newvegas/mods/86565) | 6 | Sharper Mister Gutsy. |
| 214 | [Fallout Texture Overhaul - Robots - Mister Handy](https://www.nexusmods.com/newvegas/mods/86528) | 6 | Sharper Mister Handy. |
| 215 | [Fallout Texture Overhaul - Robots - Sentry turrets](https://www.nexusmods.com/newvegas/mods/86644) | 6 | Sharper turrets. |
| 216 | [Fallout Texture Overhaul - Robots - Eyebot](https://www.nexusmods.com/newvegas/mods/86673) | 6 | Sharper Eyebots. |
| 217 | [Fallout Texture Overhaul - Robots - ED-E](https://www.nexusmods.com/newvegas/mods/86686) | 6 | Sharper ED-E. |
| 218 | [Fallout Texture Overhaul - Robots - Protectron](https://www.nexusmods.com/newvegas/mods/86774) | 6 | Sharper Protectrons. |
| 219 | [Fallout Texture Overhaul - Robots - Robobrain](https://www.nexusmods.com/newvegas/mods/86879) | 6 | Sharper Robobrains. |
| 220 | [Securitrons Of Strip](https://www.nexusmods.com/newvegas/mods/85777) | 6 | Sharper Securitrons. |
| 221 | [TheFriedTurkey 3 Creature Pack](https://www.nexusmods.com/newvegas/mods/75099) | 6 | Cazadores and giant ants from Project Mojave. |
| 222 | [The Molerat Extravaganza - Molerat Retexture](https://www.nexusmods.com/newvegas/mods/60110) | 6 | Sharper molerats. |
| 223 | [TheFriedTurkey's Bighorners](https://www.nexusmods.com/newvegas/mods/75324) | 6 | New bighorners. |
| 224 | [Fallout 4 Capital Wasteland Swampfolk](https://www.nexusmods.com/newvegas/mods/92118) | 6 | Swampfolk from the Fallout 4 port. |
| 225 | [Gutsy Handy Animated Eyes](https://www.nexusmods.com/newvegas/mods/23533) | 6 | Mister Gutsy and Handy get moving eyes like Fallout 4. |
| 226 | [NV Gutsy Handy Animated Eyes](https://www.nexusmods.com/newvegas/mods/66641) | 6 | The same for the New Vegas side. |
| 227 | [Harold Retextured (TTW)](https://www.nexusmods.com/newvegas/mods/83716) | 6 | Sharper Harold. |
| 228 | [Dogs and Coyote - Overhaul](https://www.nexusmods.com/newvegas/mods/89187) | 6 | New dogs and coyotes. |
| 229 | [Desert Natural Creatures](https://www.nexusmods.com/newvegas/mods/81493) | 6 | Desert colours for scorpions and other critters. |
| 230 | [DEATHCLAW](https://www.nexusmods.com/newvegas/mods/92203) | 6 | Detailed deathclaws. |
| 231 | [Textures Over A Very Long Time - Critters](https://www.nexusmods.com/newvegas/mods/86131) | 6 | Sharper small creatures. |
| 232 | [Decaying Ferals](https://www.nexusmods.com/newvegas/mods/83726) | 6 | Rotting feral ghouls. |
| 233 | [Super Mutants HD](https://www.nexusmods.com/newvegas/mods/64214) | 6 | Sharper super mutants. |
| 234 | [First Generation Fawkes](https://www.nexusmods.com/newvegas/mods/79167) | 6 | Fawkes from Fallout 3's first look. |
| 235 | [aMidianBorn NV Superb Mutants](https://www.nexusmods.com/newvegas/mods/78281) | 6 | Better super mutant textures. |
| 236 | [HD DogGod2k](https://www.nexusmods.com/newvegas/mods/90550) | 6 | Sharper Dog/God. |
| 237 | [Super Mutant Retex](https://www.nexusmods.com/newvegas/mods/100) | 6 | Dirtier, meaner super mutants. |
| 238 | [Menace of The New West](https://www.nexusmods.com/newvegas/mods/78217) | 6 | Super mutants in a classic stylised look. |
| 239 | [TTW Menace of The New West](https://www.nexusmods.com/newvegas/mods/80951) | 6 | The same for the Fallout 3 side. |
| 240 | [Spore Carrier HD Retexture](https://www.nexusmods.com/newvegas/mods/90575) | 6 | Sharper spore carriers. |
| 241 | [Eyes of Torment - Ghost People Retexture](https://www.nexusmods.com/newvegas/mods/83768) | 6 | Better-looking Ghost People. |
| 242 | [Earthblighted Tunnelers](https://www.nexusmods.com/newvegas/mods/84319) | 6 | Better-looking Tunnelers. |
| 243 | [Old World Blues - Unique Think Tank Members](https://www.nexusmods.com/newvegas/mods/70891) | 6 | Each Think Tank member gets its own look. |
| 244 | [OWB Brain Bots Lip Sync Animation](https://www.nexusmods.com/newvegas/mods/74239) | 6 | Brain bots move their mouths when talking. |
| 245 | [Vault 34 Ghouls have Vault Suits](https://www.nexusmods.com/newvegas/mods/75201) | 6 | Vault 34's ghouls wear vault suits. |
| 246 | [Vault 34 Ghouls Patch Plus Extras](https://www.nexusmods.com/newvegas/mods/81484) | 6 | Fixes for the one above, plus helmets on security ghouls. |

## Armor (39)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 247 | [Morinn's Upscaled Vanilla Armor Textures (MUVAT)](https://www.nexusmods.com/newvegas/mods/84282) | 6 | Sharper textures for all vanilla armour. |
| 248 | [Pip-Boy Glove replacer](https://www.nexusmods.com/newvegas/mods/90178) | 6 | A new Pip-Boy glove (the hand you wear the Pip-Boy on). |
| 249 | [Veronica Outfit Replacer](https://www.nexusmods.com/newvegas/mods/91605) | 6 | New outfit for Veronica. |
| 250 | [Clothes HD](https://www.nexusmods.com/newvegas/mods/85789) | 6 | Sharper Brotherhood clothing. |
| 251 | [Vanilla Style Pip-Boy 3000](https://www.nexusmods.com/newvegas/mods/91369) | 6 | A vanilla-style Pip-Boy 3000 model (the flat-game Pip-Boy; TTWVR draws its own wrist device). |
| 252 | [Veronika Outfit Retexture](https://www.nexusmods.com/newvegas/mods/68343) | 6 | Better Veronica outfit textures. |
| 253 | [TTW Armored Vault 101 Jumpsuit - Progress Effects](https://www.nexusmods.com/newvegas/mods/78850) | 6 | The armoured Vault 101 suit improves as the Survival Guide quest goes on. |
| 254 | [Atompunk Leather Armor - HD Retexture](https://www.nexusmods.com/newvegas/mods/83048) | 6 | Better leather armour. |
| 255 | [Atompunk Underwear](https://www.nexusmods.com/newvegas/mods/92374) | 6 | Better underwear textures. |
| 256 | [Adamowicz Vault Suits](https://www.nexusmods.com/newvegas/mods/77792) | 6 | Better vault suits. |
| 257 | [PM's HD Legion Overhaul - 2K](https://www.nexusmods.com/newvegas/mods/67595) | 6 | Better Legion armour. |
| 258 | [PM's HD Ranger Outfits - 2K](https://www.nexusmods.com/newvegas/mods/67866) | 6 | Better casual Ranger outfits. |
| 259 | [PM's HD Troopers](https://www.nexusmods.com/newvegas/mods/96613) | 6 | Better NCR trooper outfits. |
| 260 | [Decent Duster](https://www.nexusmods.com/newvegas/mods/91962) | 6 | A less ugly duster coat. |
| 261 | [Atomic Valence Tri Red](https://www.nexusmods.com/newvegas/mods/91526) | 6 | Redesigned Atomic Valence headpiece. |
| 262 | [Improved Desperado Hat](https://www.nexusmods.com/newvegas/mods/73301) | 6 | Better Desperado hat model. |
| 263 | [Heaviin's Desperado Cowboyhat Retextured](https://www.nexusmods.com/newvegas/mods/79092) | 6 | Better Desperado hat textures. |
| 264 | [PipBoyOn Node Fixes](https://www.nexusmods.com/newvegas/mods/81775) | 6 | Stops some armours flickering near the left wrist (the Pip-Boy arm). |
| 265 | [Natural Duster Coats](https://www.nexusmods.com/newvegas/mods/78260) | 6 | Better Ranger duster coats. |
| 266 | [Physically Based Rangers](https://www.nexusmods.com/newvegas/mods/70319) | 6 | Better NCR Ranger armour. |
| 267 | [Glowing Ranger Visors](https://www.nexusmods.com/newvegas/mods/86329) | 6 | Ranger helmet eyes glow. |
| 268 | [Power Armor Visual Enhancement](https://www.nexusmods.com/newvegas/mods/74786) | 6 | Better power armour with gloves. |
| 269 | [Power Armor Reshape](https://www.nexusmods.com/newvegas/mods/95248) | 6 | Bulkier power armour. |
| 270 | [Mechanical Power Armor Gloves](https://www.nexusmods.com/newvegas/mods/95248) | 6 | Mechanical power armour gloves. |
| 271 | [Hellfire Power Armor](https://www.nexusmods.com/newvegas/mods/95248) | 6 | Better Hellfire power armour. |
| 272 | [NCR salvaged power armor backpack animation](https://www.nexusmods.com/newvegas/mods/68530) | 6 | NCR salvaged power armour's backpack pumps. |
| 273 | [Ashur's T-45 Helmet (TTW)](https://www.nexusmods.com/newvegas/mods/86512) | 6 | New T-45 helmet. |
| 274 | [Rangers Don't Share Gloves](https://www.nexusmods.com/newvegas/mods/94437) | 6 | Fixes two Ranger armours sharing gloves. |
| 275 | [Radiation Suits Overhaul](https://www.nexusmods.com/newvegas/mods/94212) | 6 | Better radiation suits. |
| 276 | [Shifting Shadows - Assassin and Stealth Suit Retextures](https://www.nexusmods.com/newvegas/mods/58059) | 6 | Better stealth suits. |
| 277 | [Weathered Chinese Stealth Suit - Retexture](https://www.nexusmods.com/newvegas/mods/85731) | 6 | A worn Chinese stealth suit. |
| 278 | [Wasteland Stealth Armor TTW](https://www.nexusmods.com/newvegas/mods/85919) | 6 | A rugged stealth armour. |
| 279 | [Better Fawkes Outfit](https://www.nexusmods.com/newvegas/mods/26300) | 6 | Better Fawkes outfit. |
| 280 | [Lucky Star Necklace](https://www.nexusmods.com/newvegas/mods/89380) | 6 | Adds the Lucky Star necklace from a small encounter. |
| 281 | [Classic Brotherhood Combat Armor](https://www.nexusmods.com/newvegas/mods/84261) | 6 | Classic Brotherhood combat armour (only the parts used by the armour merge below). |
| 282 | [Classic combat armor replacer](https://www.nexusmods.com/newvegas/mods/80764) | 6 | Classic combat armour (parts for the merge below). |
| 283 | [Classic Fallout 2 combat armor High resolution](https://www.nexusmods.com/newvegas/mods/76878) | 6 | Fallout 2 combat armour (parts for the merge below). |
| 284 | [Fallout 2 combat armor mark II (green textures) v1.0.0.3](https://www.nexusmods.com/newvegas/mods/78947) | 6 | Fallout 2 combat armour Mk II (parts for the merge below). |
| 285 | It Never Gets Old VR Armor Merge | 6 | The list's own armour merge: the four above combined into one light mod. |

## Weapons (87)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 286 | [One Man's Trash is Another Man's Texture](https://www.nexusmods.com/newvegas/mods/91584) | 7 | Better textures for odd items. |
| 287 | [WAP Year One and Bonus](https://www.nexusmods.com/newvegas/mods/78140) | 7 | A big pack of high-quality gun models (WAP). |
| 288 | [WAP'ed TTW](https://www.nexusmods.com/newvegas/mods/81966) | 7 | Makes the WAP guns fit Tale of Two Wastelands. |
| 289 | [WAP - ALSID Remastered](https://www.nexusmods.com/newvegas/mods/85064) | 7 | Better .45 auto pistol. |
| 290 | [Gauss Rifle Texture Tweak](https://www.nexusmods.com/newvegas/mods/79825) | 7 | Removes fake reflections on the Gauss rifle scope. |
| 291 | [WAP Lever Action Shotgun](https://www.nexusmods.com/newvegas/mods/80223) | 7 | Better lever-action shotgun. |
| 292 | [WAP Bozar and LMG](https://www.nexusmods.com/newvegas/mods/78498) | 7 | Better Bozar. |
| 293 | [Restored Weapon Mods for WAP Year One](https://www.nexusmods.com/newvegas/mods/94716) | 7 | Restores cut attachments for the WAP guns. |
| 294 | [WAP Laser RCW](https://www.nexusmods.com/newvegas/mods/78373) | 7 | Better Laser RCW. |
| 295 | [WAP F4NV Recharger Weaponry](https://www.nexusmods.com/newvegas/mods/82044) | 7 | Better recharger weapons. |
| 296 | [Grenade Launcher - 3rd person bug fix](https://www.nexusmods.com/newvegas/mods/84375) | 7 | Fixes the grenade launcher's grenade clipping. |
| 297 | [Another Millenia - Combat Shotgun Replacer for TTW](https://www.nexusmods.com/newvegas/mods/80980) | 7 | Better combat shotgun. |
| 298 | [Chinese Pistol Replacer](https://www.nexusmods.com/newvegas/mods/89565) | 7 | Better Chinese pistol. |
| 299 | [Nail Gun Retexture](https://www.nexusmods.com/newvegas/mods/66086) | 7 | Better nail gun. |
| 300 | [Weapon Enhancement Pack](https://www.nexusmods.com/newvegas/mods/21245) | 7 | Better railway rifle. |
| 301 | [Grenade Machineguns Reborn - Weapon Overhaul](https://www.nexusmods.com/newvegas/mods/74793) | 7 | Better grenade machine guns. |
| 302 | [Grenade Machineguns Reborn ESP-Less](https://www.nexusmods.com/newvegas/mods/95305) | 7 | Makes the one above lighter on the plugin limit. |
| 303 | [Shoulder Mounted Machine Gun Replacer - Lite](https://www.nexusmods.com/newvegas/mods/89876) | 7 | Better shoulder-mounted machine gun. |
| 304 | [Tesla Cannon Animation Fix V 1.10](https://www.nexusmods.com/newvegas/mods/68892) | 7 | Fixes Tesla cannon animations. |
| 305 | [Detonators](https://www.nexusmods.com/newvegas/mods/91222) | 7 | Better detonators. |
| 306 | [Auto Melee Debulked](https://www.nexusmods.com/newvegas/mods/80858) | 7 | Better chainsaw, thermic lance, auto-axe and ripper. |
| 307 | [Ripper HD Retextures](https://www.nexusmods.com/newvegas/mods/87936) | 7 | Better ripper. |
| 308 | [Shishkebab HD Retextures](https://www.nexusmods.com/newvegas/mods/87969) | 7 | Better Shishkebab. |
| 309 | [Gauntlets Debulked](https://www.nexusmods.com/newvegas/mods/80615) | 7 | Better gauntlets. |
| 310 | [WJS's Super Sledge Ported](https://www.nexusmods.com/newvegas/mods/68146) | 7 | Better super sledge. |
| 311 | [WJS' Super Sledge Scriptrunner](https://www.nexusmods.com/newvegas/mods/84202) | 7 | Puts the super sledge in without a plugin. |
| 312 | [TTW WMIM - Minimalist Energy Weapons Sights](https://www.nexusmods.com/newvegas/mods/76382) | 7 | Cleaner energy weapon sights. |
| 313 | [AWO - Varmint Rifle](https://www.nexusmods.com/newvegas/mods/92113) | 7 | Better varmint rifle. |
| 314 | [AWO - Brush Gun and Medicine Stick](https://www.nexusmods.com/newvegas/mods/95389) | 7 | Better brush gun and Medicine Stick. |
| 315 | [AWO - LMG](https://www.nexusmods.com/newvegas/mods/91820) | 7 | Better light machine gun with a working belt. |
| 316 | [AWO Caravan Shotgun Replacer](https://www.nexusmods.com/newvegas/mods/69909) | 7 | Better Caravan shotgun. |
| 317 | [25mm Grenade APW - Replacer](https://www.nexusmods.com/newvegas/mods/89977) | 7 | Better grenade launcher APW. |
| 318 | [Gun and Friends](https://www.nexusmods.com/newvegas/mods/93026) | 7 | A big pack of better ballistic guns. |
| 319 | [Classic 10mm Pistols](https://www.nexusmods.com/newvegas/mods/94249) | 7 | Better 10mm pistols. |
| 320 | [Dri - Classic 10mm Pistols Animation](https://www.nexusmods.com/newvegas/mods/94726) | 7 | New animations for those 10mm pistols. |
| 321 | [Single Shotgun Replacer](https://www.nexusmods.com/newvegas/mods/94796) | 7 | Better single shotgun. |
| 322 | [AR Series Replacers](https://www.nexusmods.com/newvegas/mods/95415) | 7 | Better service and AR rifles. |
| 323 | [Chinese Assault Rifles](https://www.nexusmods.com/newvegas/mods/95360) | 7 | Better Chinese assault rifles. |
| 324 | [BB Guns](https://www.nexusmods.com/newvegas/mods/94084) | 7 | Better BB guns. |
| 325 | [LAER](https://www.nexusmods.com/newvegas/mods/92918) | 7 | Better LAER rifles. |
| 326 | [Pulse Guns and Sonic Emitters](https://www.nexusmods.com/newvegas/mods/92696) | 7 | Better pulse guns and sonic emitters. |
| 327 | [Explosives](https://www.nexusmods.com/newvegas/mods/93058) | 7 | Better grenades and explosives, with fixes. |
| 328 | [Classic Miniguns](https://www.nexusmods.com/newvegas/mods/93069) | 7 | Better miniguns. |
| 329 | [Hunting Shotguns](https://www.nexusmods.com/newvegas/mods/96878) | 7 | Better hunting shotgun. |
| 330 | [Plasma Defenders](https://www.nexusmods.com/newvegas/mods/93828) | 7 | Better Plasma Defender. |
| 331 | [Missile Launchers](https://www.nexusmods.com/newvegas/mods/94334) | 7 | Better missile launcher. |
| 332 | [Rock-It Launchers](https://www.nexusmods.com/newvegas/mods/92744) | 7 | Better Rock-It Launcher. |
| 333 | [Classic 9mm Pack](https://www.nexusmods.com/newvegas/mods/94443) | 7 | Better 9mm guns. |
| 334 | [Battle Rifle Beautification](https://www.nexusmods.com/newvegas/mods/93872) | 7 | Battle rifle becomes an M1 Garand. |
| 335 | [Grenade Rifle Beautification](https://www.nexusmods.com/newvegas/mods/94262) | 7 | Grenade rifle becomes an M79. |
| 336 | [Baseball Bats Ratified](https://www.nexusmods.com/newvegas/mods/94305) | 7 | Better baseball bats. |
| 337 | [Police Baton Ratified](https://www.nexusmods.com/newvegas/mods/94402) | 7 | Better police baton. |
| 338 | [Pipe Weapons Ratified](https://www.nexusmods.com/newvegas/mods/94479) | 7 | Better lead pipes and pipe weapons. |
| 339 | [Shock Batons Ratified](https://www.nexusmods.com/newvegas/mods/96594) | 7 | Better shock batons. |
| 340 | [Pickaxe Ratified](https://www.nexusmods.com/newvegas/mods/94282) | 7 | Better pickaxe. |
| 341 | [Proton Axes and X-2 Antenna Ratified](https://www.nexusmods.com/newvegas/mods/94961) | 7 | Better proton axes and X-2 antenna. |
| 342 | [Melee weapons](https://www.nexusmods.com/newvegas/mods/92350) | 7 | Better melee weapons. |
| 343 | [Power Fists](https://www.nexusmods.com/newvegas/mods/92979) | 7 | Better power fists. |
| 344 | [WAP 12.7 SMG Rebirth](https://www.nexusmods.com/newvegas/mods/73194) | 7 | Better 12.7mm SMG. |
| 345 | [WAP 12.7mm Pistol](https://www.nexusmods.com/newvegas/mods/86631) | 7 | Better 12.7mm pistol. |
| 346 | [Less Glowing Glow Sights - 12.7mm](https://www.nexusmods.com/newvegas/mods/96263) | 7 | Dimmer glow sights on that pistol. |
| 347 | [Grenade Launcher Redux](https://www.nexusmods.com/newvegas/mods/78284) | 7 | Better grenade launcher. |
| 348 | [Holorifle Redux](https://www.nexusmods.com/newvegas/mods/69607) | 7 | Better holorifle. |
| 349 | [Holorifle Redux Plus](https://www.nexusmods.com/newvegas/mods/90491) | 7 | Improvements on the holorifle above. |
| 350 | [Cryolator - 2k](https://www.nexusmods.com/newvegas/mods/89533) | 7 | Sharper Cryolator. |
| 351 | [EVE - Lite](https://www.nexusmods.com/newvegas/mods/89410) | 7 | Better energy weapon look (a light version). |
| 352 | [Energy and Associates](https://www.nexusmods.com/newvegas/mods/95095) | 7 | Better plasma pistol. |
| 353 | [Physically Based Plasma Rifles](https://www.nexusmods.com/newvegas/mods/83883) | 7 | Better plasma rifles. |
| 354 | [Physically Based Plasma Rifles - TTW](https://www.nexusmods.com/newvegas/mods/87074) | 7 | Makes the one above fit Tale of Two Wastelands. |
| 355 | [Physically Based Blaster](https://www.nexusmods.com/newvegas/mods/86111) | 7 | Better alien blaster. |
| 356 | [5.56 Ammo Boxes](https://www.nexusmods.com/newvegas/mods/88184) | 7 | 5.56 ammo shown as boxes. |
| 357 | [Bullet Casings Redone](https://www.nexusmods.com/newvegas/mods/69925) | 7 | Better bullet casings. |
| 358 | [Enhanced Spanner ESPLESS](https://www.nexusmods.com/newvegas/mods/93044) | 7 | Better spanner. |
| 359 | [Euclid's C-Finder Retexture](https://www.nexusmods.com/newvegas/mods/68624) | 7 | Better Euclid's C-Finder. |
| 360 | [FNV Clean Animations - Zeta Weapons Pack (TTW)](https://www.nexusmods.com/newvegas/mods/93172) | 7 | New animations for the Mothership Zeta weapons. |
| 361 | [Hit - Binoculars Anim Set](https://www.nexusmods.com/newvegas/mods/81154) | 7 | You raise the binoculars to your eyes. |
| 362 | [Hit - Chinese Officer Sword Anim Set](https://www.nexusmods.com/newvegas/mods/77128) | 7 | Animations for the Chinese officer sword. |
| 363 | [Immersive Dog Tag Fist Retexture](https://www.nexusmods.com/newvegas/mods/72616) | 7 | Better dog-tag fist. |
| 364 | [Improved Heavy Weapons Textures](https://www.nexusmods.com/newvegas/mods/56314) | 7 | Better heavy weapons. |
| 365 | [Mothership Zeta Crew Alien Weapon Retexture](https://www.nexusmods.com/newvegas/mods/18490) | 7 | Darker alien weapons. |
| 366 | [Neglected Weapon Texture Tweaks](https://www.nexusmods.com/newvegas/mods/72434) | 7 | Better nail board and sledgehammer. |
| 367 | [NVAO Melee - B42 Loot Patch](https://www.nexusmods.com/newvegas/mods/88830) | 7 | Patch: melee animations with the grab-items mod. |
| 368 | [Flare Guns (Vanilla Plus)](https://www.nexusmods.com/newvegas/mods/91931) | 7 | Better flare guns with their own animations. |
| 369 | [Philekos Tesla-Cannon Retexture](https://www.nexusmods.com/newvegas/mods/39499) | 7 | Better Tesla cannon. |
| 370 | [Shadowstrike Katana Replacer](https://www.nexusmods.com/newvegas/mods/89333) | 7 | Adds the Shadowstrike katana (or replaces a sword with it). |
| 371 | [Shishkebab Ratified](https://www.nexusmods.com/newvegas/mods/96450) | 7 | Better Shishkebab and Gehenna. |
| 372 | It Never Gets Old VR Weapon Configs | 7 | The list's own weapon settings (made by the list author, renamed with the list). |

## Gameplay (34)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 373 | [Agua Fria](https://www.nexusmods.com/newvegas/mods/94767) | 4 | The game designer's own rebalance (JSawyer style): tougher, slower levelling, item weights. |
| 374 | [Agua Fria - TTW](https://www.nexusmods.com/newvegas/mods/94804) | 4 | The same rebalance for Tale of Two Wastelands. |
| 375 | [SMAC - Simple Melee Attack Cancelling and Parry](https://www.nexusmods.com/newvegas/mods/82732) | 4 | Cancel melee swings and parry. |
| 376 | [Blitz Perk (Fallout New Vegas Version)](https://www.nexusmods.com/newvegas/mods/82890) | 4 | Fallout 4's Blitz perk. |
| 377 | [DT Bypass Overhaul - espless](https://www.nexusmods.com/newvegas/mods/87938) | 4 | Rebalances how armour-piercing ammo works. |
| 378 | [Neglected Weapon Buff](https://www.nexusmods.com/newvegas/mods/87937) | 4 | Shotguns, flamers and energy weapons hit harder. |
| 379 | [Less Tedious TTW](https://www.nexusmods.com/newvegas/mods/92013) | 4 | Takes some grind out of Tale of Two Wastelands. |
| 380 | [Less Tedious TTW - Armor Balance for Creatures](https://www.nexusmods.com/newvegas/mods/92013) | 4 | Creature armour balance for the one above. |
| 381 | [Special Ammo for Special Enemies](https://www.nexusmods.com/newvegas/mods/92013) | 4 | Special ammo works better on the enemies it is meant for. |
| 382 | [Supplemental Ammo Crafting](https://www.nexusmods.com/newvegas/mods/76175) | 4 | Craft and break down ammo types that were missing recipes. |
| 383 | [Barrel Cooker](https://www.nexusmods.com/newvegas/mods/85353) | 4 | Cook food on any burning barrel. |
| 384 | [Repeatable Quests Rewards Rebalanced](https://www.nexusmods.com/newvegas/mods/89893) | 4 | Repeatable quests pay less (less game-breaking money). |
| 385 | [Follower Formula Redone](https://www.nexusmods.com/newvegas/mods/71490) | 4 | How many companions you can have depends on Charisma. |
| 386 | [Accuracy Manager (NVSE)](https://www.nexusmods.com/newvegas/mods/88215) | 4 | Tunes how accurate enemies are. |
| 387 | [NPC Accuracy Manager Extended Base Preset](https://www.nexusmods.com/newvegas/mods/89059) | 4 | Ready-made settings for the one above. |
| 388 | [NPCs Sprint kNVSE - ESPless](https://www.nexusmods.com/newvegas/mods/83745) | 4 | Enemies sprint in combat. |
| 389 | [B42 Melee Bash](https://www.nexusmods.com/newvegas/mods/68055) | 4 | Hit people with your gun's butt (melee with any gun). |
| 390 | [B42 True Leaning - Contextual - ESPless](https://www.nexusmods.com/newvegas/mods/81872) | 4 | Lean around corners. |
| 391 | [JAM - Just Assorted Mods](https://www.nexusmods.com/newvegas/mods/66666) | 4 | Small helpers: dynamic crosshair, hit markers, hit direction, objective markers, hold breath. |
| 392 | [JAM - JLM Hide Fix](https://www.nexusmods.com/newvegas/mods/90618) | 4 | Fixes the loot menu showing hidden items. |
| 393 | [Clean Just Assorted Mods](https://www.nexusmods.com/newvegas/mods/82724) | 4 | Cleaner pictures for those helpers. |
| 394 | [Weapon Requirements System](https://www.nexusmods.com/newvegas/mods/69161) | 4 | Weapons need enough strength and skill to handle well. |
| 395 | [Bottle the Water](https://www.nexusmods.com/newvegas/mods/83913) | 4 | Fill empty bottles at water sources. |
| 396 | [No Stealthboy In Power Armor](https://www.nexusmods.com/newvegas/mods/79633) | 4 | No Stealth Boys in power armour. |
| 397 | [Cookable Grenades](https://www.nexusmods.com/newvegas/mods/81678) | 4 | Hold a grenade to shorten its fuse. |
| 398 | [Nail Gun Semi Auto Rework](https://www.nexusmods.com/newvegas/mods/74465) | 4 | Nail gun becomes semi-automatic. |
| 399 | [Simple Scripted Trash Ownership Removal](https://www.nexusmods.com/newvegas/mods/90037) | 4 | Picking up junk is not stealing. |
| 400 | [V.A.T.S Resistances](https://www.nexusmods.com/newvegas/mods/94375) | 4 | VATS resistances. |
| 401 | [True Vendor Specialization TTW - ESPless](https://www.nexusmods.com/newvegas/mods/92062) | 4 | Each shop sells what fits it. |
| 402 | [RAD - Radiation (is) Actually Dangerous - Overhaul](https://www.nexusmods.com/newvegas/mods/71541) | 4 | Radiation becomes a real danger. |
| 403 | [RAD Fixed Plugin TTW](https://www.nexusmods.com/newvegas/mods/96264) | 4 | Fixes for the radiation mod in Tale of Two Wastelands. |
| 404 | [TTW - Less Super Mutant Overlords](https://www.nexusmods.com/newvegas/mods/92643) | 4 | Fewer super mutant overlords in the Capital Wasteland. |
| 405 | [Gun Runners' Arsenal - Unique Weapons Relocated for TTW](https://www.nexusmods.com/newvegas/mods/84146) | 4 | Moves Gun Runners' Arsenal unique weapons into the world. |
| 406 | [TTW Ammo Press Rebalanced](https://www.nexusmods.com/newvegas/mods/92335) | 4 | The ammo press can no longer melt thousands of rounds at once. |

## Immersion (26)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 407 | [(Benny Humbles You) and Steals Your Stuff](https://www.nexusmods.com/newvegas/mods/71112) | 4 | Benny takes your gear at the start, keeping the early game hard. |
| 408 | [TTW - Start Option Remover](https://www.nexusmods.com/newvegas/mods/80030) | 4 | Removes the start-option choice. |
| 409 | [Courier Head Bandage](https://www.nexusmods.com/newvegas/mods/80476) | 4 | A head bandage for the Courier at the start. |
| 410 | [The Courier looks like a Headshot Patient](https://www.nexusmods.com/newvegas/mods/80897) | 4 | The Courier wakes up looking like a patient. |
| 411 | [TTW Quick Train To NV Prompt](https://www.nexusmods.com/newvegas/mods/82311) | 4 | A prompt to take the train straight to New Vegas when leaving Vault 101. |
| 412 | [Better Weapon Restrictions and Fixes](https://www.nexusmods.com/newvegas/mods/87012) | 4 | Fixes buggy weapon bans (casinos and so on). |
| 413 | [TTW BiReputationChecks](https://www.nexusmods.com/newvegas/mods/96508) | 4 | Merges six small reputation plugins into one. |
| 414 | [TTW - Capital Wasteland Adjustments](https://www.nexusmods.com/newvegas/mods/94548) | 4 | Adjustments to the Capital Wasteland. |
| 415 | [Cooper Howard reference - ESPless (TTW)](https://www.nexusmods.com/newvegas/mods/87954) | 4 | A small Cooper Howard (Fallout TV show) reference. |
| 416 | [A Friend to Animals - Optional Moira Objectives Al](https://www.nexusmods.com/newvegas/mods/88342) | 4 | Moira's objectives can be done without killing. |
| 417 | [No Random Enclave Hellfire trooper Spawns (TTW)](https://www.nexusmods.com/newvegas/mods/71671) | 4 | Fewer random Enclave Hellfire troopers. |
| 418 | [RootnLoot](https://www.nexusmods.com/newvegas/mods/59378) | 4 | Desks and lockers you could not open become lootable. |
| 419 | [New Vegas Plastic Surgeons](https://www.nexusmods.com/newvegas/mods/78891) | 4 | Some New Vegas doctors can change your face. |
| 420 | [Bad Touch NVSE](https://www.nexusmods.com/newvegas/mods/83782) | 4 | Touching fire, electricity and other hazards hurts. |
| 421 | [Autumn's 10mm Pistol Placed](https://www.nexusmods.com/newvegas/mods/94329) | 4 | Colonel Autumn's 10mm pistol placed where it should be. |
| 422 | [Quick Disarm](https://www.nexusmods.com/newvegas/mods/88126) | 4 | Disarm traps instantly without a pop-up. |
| 423 | [No More Useless Chem Sets](https://www.nexusmods.com/newvegas/mods/83968) | 4 | Removes chemistry sets you cannot use. |
| 424 | [Casino Exchange All](https://www.nexusmods.com/newvegas/mods/35701) | 4 | Trade all chips or money at once at casinos. |
| 425 | [Dialogue Emotion Manager NVSE](https://www.nexusmods.com/newvegas/mods/90511) | 4 | Lets dialogue use better facial expressions. |
| 426 | [DEE (More Expressive) - Pluginless](https://www.nexusmods.com/newvegas/mods/90523) | 4 | More expressive faces in conversations. |
| 427 | [Essential Caravan Merchants](https://www.nexusmods.com/newvegas/mods/79005) | 4 | Small trade tweaks for Tale of Two Wastelands. |
| 428 | [No Naked Caravaneers](https://www.nexusmods.com/newvegas/mods/92229) | 4 | Caravan traders wear clothes. |
| 429 | [Animated Moments](https://www.nexusmods.com/newvegas/mods/92752) | 4 | First-person animations for key story moments. |
| 430 | [Lore Friendly 1st Recon ESPless](https://www.nexusmods.com/newvegas/mods/91637) | 4 | Boone's old unit gets fitting gear. |
| 431 | [Worthless Water ESPless](https://www.nexusmods.com/newvegas/mods/91575) | 4 | Water can be worthless (pairs with bottling water). |
| 432 | [Post-Game Dialogue Restoration](https://www.nexusmods.com/newvegas/mods/96302) | 4 | Restores cut end-game dialogue. |

## Worldspace Edits (51)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 433 | [Strip Lights Region Fix - TTW](https://www.nexusmods.com/newvegas/mods/73596) | 3 | Fixes the Strip's lights. |
| 434 | [Mojave Scenery Overhaul](https://www.nexusmods.com/newvegas/mods/89867) | 3 | Remakes dull places in the Mojave. |
| 435 | [Mojave Scenery Overhaul - TTW Activators](https://www.nexusmods.com/newvegas/mods/77674) | 3 | Patch: the one above with Tale of Two Wastelands. |
| 436 | [Red On The Rocks](https://www.nexusmods.com/newvegas/mods/80534) | 3 | Red Rock Canyon reworked. |
| 437 | [Home and Safehouse Tweaks - TTW](https://www.nexusmods.com/newvegas/mods/74391) | 3 | More containers and crafting spots in player homes. |
| 438 | [Zion landscape enhanced](https://www.nexusmods.com/newvegas/mods/88337) | 3 | More detail on Zion's cliffs. |
| 439 | [Hidden Valley Overhauled](https://www.nexusmods.com/newvegas/mods/70859) | 3 | Hidden Valley bunker reworked. |
| 440 | [Bathroom Doors Overhaul](https://www.nexusmods.com/newvegas/mods/69486) | 3 | Bathroom doors added. |
| 441 | [Semi-Transparent Door Glass TTW - BOS](https://www.nexusmods.com/newvegas/mods/89066) | 3 | See-through glass in doors. |
| 442 | [Sierra Madre Suite Windows](https://www.nexusmods.com/newvegas/mods/80655) | 3 | See-through windows in the Sierra Madre suite. |
| 443 | [Miscellaneous Windows](https://www.nexusmods.com/newvegas/mods/85573) | 3 | Windows added in several buildings. |
| 444 | [The High Road - Building Density](https://www.nexusmods.com/newvegas/mods/79815) | 3 | More buildings on the High Road (Lonesome Road). |
| 445 | [Lived-In Freeside](https://www.nexusmods.com/newvegas/mods/93496) | 3 | Freeside looks lived-in. |
| 446 | [Freeside Facelift LITE](https://www.nexusmods.com/newvegas/mods/72411) | 3 | Freeside facelift (light version). |
| 447 | [Freeside Facelift Patch](https://www.nexusmods.com/newvegas/mods/93496) | 3 | Patch for the one above. |
| 448 | [Freeside Facelift Lite Patch ESPless](https://www.nexusmods.com/newvegas/mods/94301) | 3 | Another patch for it. |
| 449 | [Lived-In Strip Courtyard](https://www.nexusmods.com/newvegas/mods/96132) | 3 | Lived-in Strip courtyard. |
| 450 | [Simple Open Strip](https://www.nexusmods.com/newvegas/mods/73127) | 3 | The Strip opened up into one area (no loading doors). |
| 451 | [The Strip - 2023 Lite](https://www.nexusmods.com/newvegas/mods/82959) | 3 | The Strip made to look more like the early showings. |
| 452 | [The Strip - 2023 Lite - TTW Patch](https://www.nexusmods.com/newvegas/mods/82959) | 3 | Patch: the one above with Tale of Two Wastelands. |
| 453 | [Strip 2023 Lite Trees](https://www.nexusmods.com/newvegas/mods/79712) | 3 | Palm trees along the Strip. |
| 454 | [Gomorrah Imposter](https://www.nexusmods.com/newvegas/mods/92159) | 3 | Better far-away Gomorrah. |
| 455 | [Strip Wall Billboards](https://www.nexusmods.com/newvegas/mods/56257) | 3 | Billboards on the Strip wall. |
| 456 | [Better Factories](https://www.nexusmods.com/newvegas/mods/94972) | 3 | More detail on factories. |
| 457 | [Better Factories STDG Patch BOS](https://www.nexusmods.com/newvegas/mods/94972) | 3 | Patch for the one above. |
| 458 | [Ultra Luxe Fountain Expanded](https://www.nexusmods.com/newvegas/mods/69781) | 3 | A bigger Ultra-Luxe fountain. |
| 459 | [SUPER Lively New Vegas](https://www.nexusmods.com/newvegas/mods/86605) | 3 | Brings life to the Strip and Freeside (more people and things going on). |
| 460 | [SUPER Lively New Vegas - Bathroom Doors Patch](https://www.nexusmods.com/newvegas/mods/86605) | 3 | Patch: the one above with the bathroom doors. |
| 461 | [Lucky 38 Lights Redone](https://www.nexusmods.com/newvegas/mods/73273) | 3 | Better Lucky 38 lights. |
| 462 | [Lucky 38 Exterior Remastered](https://www.nexusmods.com/newvegas/mods/81005) | 3 | Better Lucky 38 outside. |
| 463 | [Lucky 38 Exterior Remastered - Compatibility Edition](https://www.nexusmods.com/newvegas/mods/86590) | 3 | Compatibility version of the one above. |
| 464 | [Lucky 38 Exterior Remastered darker mesh](https://www.nexusmods.com/newvegas/mods/81005) | 3 | Darker Lucky 38 model option. |
| 465 | [Lucky 38 Mojave View - ESPless](https://www.nexusmods.com/newvegas/mods/96444) | 3 | A real view from the top of the Lucky 38. |
| 466 | [Strip Lights Region Fix ESM - Lucky 38 Exterior Remastered Patch](https://www.nexusmods.com/newvegas/mods/95985) | 3 | Patch: Strip lights with the Lucky 38. |
| 467 | [Camp McCarran Animated Monorail](https://www.nexusmods.com/newvegas/mods/70213) | 3 | Camp McCarran's monorail moves. |
| 468 | [AnimatedMonorail-Luck38ext-SLRF](https://www.nexusmods.com/newvegas/mods/95985) | 3 | Patch: monorail with the Lucky 38 and Strip lights. |
| 469 | [New Vegas Interior Optimization Project](https://www.nexusmods.com/newvegas/mods/96267) | 3 | Faster New Vegas interiors. |
| 470 | [New Vegas Interior Optimization Patches](https://www.nexusmods.com/newvegas/mods/96267) | 3 | Patches for the one above. |
| 471 | [New Vegas Interior Optimization Project (McCarran Concourse)](https://www.nexusmods.com/newvegas/mods/96267) | 3 | The same for McCarran's concourse. |
| 472 | [Fallout 3 TTW Interior Optimization Project](https://www.nexusmods.com/newvegas/mods/85909) | 3 | Faster Fallout 3 interiors. |
| 473 | [Improved Highways](https://www.nexusmods.com/newvegas/mods/93430) | 3 | Details on Vegas highways. |
| 474 | [New Vegas Suburban Overhaul](https://www.nexusmods.com/newvegas/mods/80526) | 3 | Suburbs reworked. |
| 475 | [Simple Mojave Urbanization](https://www.nexusmods.com/newvegas/mods/85729) | 3 | A more built-up Mojave. |
| 476 | [Lived-In New Vegas](https://www.nexusmods.com/newvegas/mods/95255) | 3 | New Vegas looks lived-in. |
| 477 | [Interiors Improved - Vault 21](https://www.nexusmods.com/newvegas/mods/84082) | 3 | Vault 21 reworked. |
| 478 | [Vault 21 Improved and Fixed](https://www.nexusmods.com/newvegas/mods/85642) | 3 | Fixes for the one above. |
| 479 | [Windows of the Mojave](https://www.nexusmods.com/newvegas/mods/67247) | 3 | Windows where buildings should have them. |
| 480 | [Scrapyard Services](https://www.nexusmods.com/newvegas/mods/93099) | 3 | Buildings at the scrapyard. |
| 481 | [Assigned Living - Dynamic Lone Wanderer Vault Room](https://www.nexusmods.com/newvegas/mods/95822) | 3 | Your Vault 101 room gets decoration. |
| 482 | [The Platinum Vault](https://www.nexusmods.com/newvegas/mods/96071) | 3 | The Securitron vault made grander. |
| 483 | [Ruins of South Vegas](https://www.nexusmods.com/newvegas/mods/96563) | 3 | Ruined skyscrapers south of Vegas. |

## Lod Resources (28)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 484 | [Much Needed LOD](https://www.nexusmods.com/newvegas/mods/64805) | 3 | Far-away versions of cars, trucks and so on. |
| 485 | [LOD additions and improvements](https://www.nexusmods.com/newvegas/mods/61206) | 3 | Far-away shape improvements (used when building the far view). |
| 486 | [FNV LOD Supplementation](https://www.nexusmods.com/newvegas/mods/72099) | 3 | More far-away shapes. |
| 487 | [TCM's LOD Overhaul](https://www.nexusmods.com/newvegas/mods/70155) | 3 | Better far-away land and objects. |
| 488 | [More LODs Additions and fixes](https://www.nexusmods.com/newvegas/mods/81751) | 3 | More far-away shapes and fixes. |
| 489 | [Wasted LOD - Cliffs of Mojave](https://www.nexusmods.com/newvegas/mods/83316) | 3 | Rebuilt cliffs and rocks, seamless from near to far (Mojave). |
| 490 | [Different LOD mods little tweaks and additions](https://www.nexusmods.com/newvegas/mods/81981) | 3 | Small far-view tweaks. |
| 491 | [LODIFY - Level of detail improvement for your Fallout (TTW And NV Lods)](https://www.nexusmods.com/newvegas/mods/84165) | 3 | Better far view for both games. |
| 492 | [Decent LOD Kit](https://www.nexusmods.com/newvegas/mods/88979) | 3 | Far views for lamps, roads, casinos and more. |
| 493 | [TTW Fallout 3 LOD](https://www.nexusmods.com/newvegas/mods/90327) | 3 | Far view for the Fallout 3 side. |
| 494 | [Physically Based LOD](https://www.nexusmods.com/newvegas/mods/93393) | 3 | Better far versions of landmark buildings. |
| 495 | [VNV LOD Guide Plugins Merge](https://www.nexusmods.com/newvegas/mods/79358) | 3 | Plugins from the Viva New Vegas far-view guide. |
| 496 | [Wasted LOD - Cliffs of DC](https://www.nexusmods.com/newvegas/mods/79734) | 3 | Rebuilt cliffs and rocks, seamless from near to far (Capital Wasteland). |
| 497 | [Sqeps Random TTW LOD Hub](https://www.nexusmods.com/newvegas/mods/94042) | 3 | Far-view fixes for Tale of Two Wastelands. |
| 498 | [Wasted Return of LOD TTW](https://www.nexusmods.com/newvegas/mods/90147) | 3 | Megaton and Paradise Falls show the world outside. |
| 499 | [Nuclear Core](https://www.nexusmods.com/newvegas/mods/88902) | 3 | Fixes and lightens far-away models from all the far-view mods. |
| 500 | [Nuclear Trees - Vanilla](https://www.nexusmods.com/newvegas/mods/88902) | 3 | Far-away trees (vanilla). |
| 501 | [Red Rocket - LOD Improved](https://www.nexusmods.com/newvegas/mods/88762) | 3 | Better far-away Red Rocket stations. |
| 502 | [Mojave Skylines - Lights of Vegas - Distant Lights](https://www.nexusmods.com/newvegas/mods/93491) | 3 | New Vegas lit up at night, seen from far away. |
| 503 | [Lights of Vegas - Pollution](https://www.nexusmods.com/newvegas/mods/93491) | 3 | Light glow over Vegas at night. |
| 504 | [Lights of Vegas - Signage](https://www.nexusmods.com/newvegas/mods/93491) | 3 | Far-away neon signs. |
| 505 | [Mojave Skylines - Exteriors](https://www.nexusmods.com/newvegas/mods/91853) | 3 | A real Vegas skyline from out in the Mojave. |
| 506 | [Mojave Skylines - Lights of Vegas Windows fix](https://www.nexusmods.com/newvegas/mods/94347) | 3 | Fix for the Vegas lights' windows. |
| 507 | [Decent LOD Kit -- Skylines patch](https://www.nexusmods.com/newvegas/mods/88979) | 3 | Patch: far-view kit with the skyline. |
| 508 | [Wasted Quarry](https://www.nexusmods.com/newvegas/mods/83789) | 3 | Sharper quarry rocks. |
| 509 | [Mojave Mountain Ranges](https://www.nexusmods.com/newvegas/mods/95940) | 3 | Mount Charleston and nearby mountains made real mountains. |
| 510 | [Mojave Mountains](https://www.nexusmods.com/newvegas/mods/95819) | 3 | Distant desert mountains on the horizon. |
| 511 | [Desert Outskirts](https://www.nexusmods.com/newvegas/mods/94291) | 3 | Plants and rocks out in the empty desert. |

## Worldspace Meshes & Textures (53)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 512 | [Meshes and Collision - Totally Enhanced Nifs (MAC-TEN)](https://www.nexusmods.com/newvegas/mods/83815) | 3 | Fixes holes and errors in thousands of world models. |
| 513 | [MAC-10 F3 TTW](https://www.nexusmods.com/newvegas/mods/90284) | 3 | The same for the Fallout 3 side. |
| 514 | [Lighting Enhanced Normal Textures (LENT)](https://www.nexusmods.com/newvegas/mods/93697) | 3 | Better lighting on surfaces. |
| 515 | [Items Transformed - Enhanced Meshes (ITEM)](https://www.nexusmods.com/newvegas/mods/85622) | 3 | Fixes floating items and holes in item models. |
| 516 | [It Never Gets Old VR Worldspace Merge](https://www.nexusmods.com/newvegas/mods/63580) | 3 | The list's own world merge: many small world-object mods combined into one. |
| 517 | [Nut Water Overhaul](https://www.nexusmods.com/newvegas/mods/75995) | 3 | Prettier water (as far as the old water shader allows). |
| 518 | [Landscape Texture Improvements](https://www.nexusmods.com/newvegas/mods/83425) | 3 | Hides seams between ground textures. |
| 519 | [Ashens Animations Merged](https://www.nexusmods.com/newvegas/mods/96641) | 3 | Cloth and drapes that move. |
| 520 | [Vurt's Improved Plants](https://www.nexusmods.com/newvegas/mods/66898) | 3 | Better plants. |
| 521 | [Micro Clutter](https://www.nexusmods.com/newvegas/mods/74267) | 3 | Better small, untouched objects. |
| 522 | [Classy Clutter Compilation](https://www.nexusmods.com/newvegas/mods/88919) | 3 | Better clutter (bottles, tins, odds and ends). |
| 523 | [Cleaner Classy Clutter Compilation Cabinets](https://www.nexusmods.com/newvegas/mods/94533) | 3 | Cleaner display cabinets. |
| 524 | [aubri's replacers](https://www.nexusmods.com/newvegas/mods/88405) | 3 | Better random objects. |
| 525 | [Stealthly Stealth-Boy rextexture](https://www.nexusmods.com/newvegas/mods/82944) | 3 | Better Stealth Boy. |
| 526 | [Models_Replacement](https://www.nexusmods.com/newvegas/mods/89608) | 3 | Better objects, some with open/close animations. |
| 527 | [It Never Gets Old VR - Dead Money Furniture Mesh Replacers](https://www.nexusmods.com/newvegas/mods/89174) | 3 | The list's own Dead Money furniture. |
| 528 | [Classic Props](https://www.nexusmods.com/newvegas/mods/92285) | 3 | Better small props. |
| 529 | [Better Glassware](https://www.nexusmods.com/newvegas/mods/94323) | 3 | Better glassware. |
| 530 | [Physically Based Wood Crates](https://www.nexusmods.com/newvegas/mods/76089) | 3 | Better wooden crates. |
| 531 | [Physically Based Collection](https://www.nexusmods.com/newvegas/mods/77524) | 3 | Better everyday objects (a first pack). |
| 532 | [Physically Based Collection 2](https://www.nexusmods.com/newvegas/mods/85122) | 3 | 85 more better objects. |
| 533 | [Kitchen Set](https://www.nexusmods.com/newvegas/mods/72786) | 3 | Better kitchen things. |
| 534 | [Coffee Kettle - Replacer](https://www.nexusmods.com/newvegas/mods/73682) | 3 | Better coffee kettle. |
| 535 | [Physically Based Beverages](https://www.nexusmods.com/newvegas/mods/80546) | 3 | Better drinks. |
| 536 | [Physically Based Mail](https://www.nexusmods.com/newvegas/mods/89869) | 3 | Better mail and letters. |
| 537 | [High Res Water](https://www.nexusmods.com/newvegas/mods/64686) | 3 | Better water bottles. |
| 538 | [The Mug](https://www.nexusmods.com/newvegas/mods/95282) | 3 | Better mug. |
| 539 | [Animated Wardrobe Replacer](https://www.nexusmods.com/newvegas/mods/72611) | 3 | Wardrobes that open. |
| 540 | [Shack Cabinets ReHammered](https://www.nexusmods.com/newvegas/mods/96685) | 3 | Better shack cabinets. |
| 541 | [Zion Bridges ReHammered](https://www.nexusmods.com/newvegas/mods/96788) | 3 | Better Zion bridges. |
| 542 | [Gloomy Graves](https://www.nexusmods.com/newvegas/mods/92732) | 3 | Better graves. |
| 543 | [Vases Replanted](https://www.nexusmods.com/newvegas/mods/93974) | 3 | Better vases. |
| 544 | [Planters Replanted](https://www.nexusmods.com/newvegas/mods/93684) | 3 | Better planters. |
| 545 | [3D Trash](https://www.nexusmods.com/newvegas/mods/92592) | 3 | Litter on streets in 3D. |
| 546 | [Semi-Transparent Door Glass Glass Overhaul](https://www.nexusmods.com/newvegas/mods/93361) | 3 | Better door glass. |
| 547 | [Office Doorverhaul](https://www.nexusmods.com/newvegas/mods/93336) | 3 | Better office doors. |
| 548 | [STDGGO - Office Doorverhaul Patch](https://www.nexusmods.com/newvegas/mods/93361) | 3 | Patch: the two above together. |
| 549 | [STDGGO - Office Doorverhaul RTR Patch](https://www.nexusmods.com/newvegas/mods/93361) | 3 | Patch: the same with real-time reflections. |
| 550 | [Mesh Replacer - Billiards](https://www.nexusmods.com/newvegas/mods/89296) | 3 | Better billiard tables. |
| 551 | [Vintage Globe](https://www.nexusmods.com/newvegas/mods/69393) | 3 | Better globe. |
| 552 | [Classic Stimpak - Replacer](https://www.nexusmods.com/newvegas/mods/94882) | 3 | Better stimpak (classic look). |
| 553 | [Ascended TV Set](https://www.nexusmods.com/newvegas/mods/85921) | 3 | Better TV. |
| 554 | [Ascended Stools](https://www.nexusmods.com/newvegas/mods/86159) | 3 | Better stools. |
| 555 | [Ascended Telephone](https://www.nexusmods.com/newvegas/mods/86518) | 3 | Better telephone. |
| 556 | [Ascended Tables](https://www.nexusmods.com/newvegas/mods/86848) | 3 | Better tables. |
| 557 | [Real Campfires - Base Object Swapper](https://www.nexusmods.com/newvegas/mods/84714) | 3 | Campfires you can actually use. |
| 558 | [New Vegas Palm Trees Enhanced](https://www.nexusmods.com/newvegas/mods/83261) | 3 | Better palm trees on the Strip. |
| 559 | [OWB Hanging Objects Animation Restored](https://www.nexusmods.com/newvegas/mods/87591) | 3 | Hanging things in Big MT sway again. |
| 560 | [Reforged Platinum Chip - B42 Interact Compatible](https://www.nexusmods.com/newvegas/mods/83803) | 3 | Better Platinum Chip. |
| 561 | [Wasted Pines](https://www.nexusmods.com/newvegas/mods/84471) | 3 | Better pines in Jacobstown. |
| 562 | [Nuclear Trees - Wasted Pines Patch](https://www.nexusmods.com/newvegas/mods/88902) | 3 | Patch: far view for those pines. |
| 563 | [Desolation Flora](https://www.nexusmods.com/newvegas/mods/25364) | 3 | More fir trees in the Capital Wasteland. |
| 564 | [Nuclear Trees - Desolation Flora Patch](https://www.nexusmods.com/newvegas/mods/88902) | 3 | Patch: far view for those firs. |

## Quests & Adventures (3)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 565 | [Functional Post Game Ending Lite](https://www.nexusmods.com/newvegas/mods/73668) | 3 | Keep playing after the New Vegas ending. |
| 566 | [TTW No Hardcore Sacrifice](https://www.nexusmods.com/newvegas/mods/75979) | 3 | Fixes a hardcore-mode problem in Tale of Two Wastelands. |
| 567 | [Rendezvous at Union](https://www.nexusmods.com/newvegas/mods/83386) | 3 | A small new quest at Union Station. |

## Sounds & Music (14)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 568 | [It Never Gets Old VR - Menu Music Replacer](https://www.nexusmods.com/newvegas/mods/72314) | 3 | The list's menu music (silenced by our own main-menu mod). |
| 569 | [Restored Physics Sounds](https://www.nexusmods.com/newvegas/mods/90895) | 3 | Restores missing sounds when objects hit things. |
| 570 | [Honest Hearts - Cave Rain Sound Fix](https://www.nexusmods.com/newvegas/mods/90744) | 3 | Fixes the bad rain sound in Honest Hearts caves. |
| 571 | [Some UI Sounds (SUS) - Vanilla Blend](https://www.nexusmods.com/newvegas/mods/77842) | 3 | New menu sounds. |
| 572 | [Immersive Pickup Sound - Remastered](https://www.nexusmods.com/newvegas/mods/61815) | 3 | Pick-up sounds that match the item. |
| 573 | [Immersive Pickup Sounds Even More Patched - TTW](https://www.nexusmods.com/newvegas/mods/89062) | 3 | Patch: those sounds for more items. |
| 574 | [Some Additional Sounds (SAS)](https://www.nexusmods.com/newvegas/mods/85853) | 3 | Sounds for things that had none. |
| 575 | [Feminine Sound Variants - ESPless](https://www.nexusmods.com/newvegas/mods/85823) | 3 | Female sound versions when playing a woman. |
| 576 | [Weapon Iron Sights Foley - Espless](https://www.nexusmods.com/newvegas/mods/90670) | 3 | Sounds when you raise your sights. |
| 577 | [B42 Weapon Iron Sights Foley - MONO](https://www.nexusmods.com/newvegas/mods/90719) | 3 | The same, in mono. |
| 578 | [Subtle Rifle Equip Sound](https://www.nexusmods.com/newvegas/mods/90498) | 3 | A quieter rifle draw sound. |
| 579 | [P.A.M.S. - Power Armor Movement Sounds](https://www.nexusmods.com/newvegas/mods/78314) | 3 | Hydraulic footstep sounds in power armour. |
| 580 | [Improved Vertibird Sounds](https://www.nexusmods.com/newvegas/mods/90799) | 3 | Better Vertibird sounds. |
| 581 | [All Weapon Sound Overhaul Modern Edition Redone - AWSOMER](https://www.nexusmods.com/newvegas/mods/84235) | 3 | All weapon sounds replaced. |

## Weather & Lighting (28)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 582 | [Vanilla Plus Tonemapper](https://www.nexusmods.com/newvegas/mods/91500) | 3 | New brightness and colour shader (tonemapper). Our "smooth sky" add-on changes a copy of it. |
| 583 | [Vanilla Plus AO](https://www.nexusmods.com/newvegas/mods/94824) | 3 | Soft shadows in corners and creases (ambient occlusion). One of LOD Flicker Fix's add-ons (FO-001 tests). |
| 584 | [Modern ImageSpace FX](https://www.nexusmods.com/newvegas/mods/93870) | 3 | Shorter, softer screen effects (concussion and so on): screen effects, the VR rule says off. |
| 585 | [Clip Distance Setter (Interior Fog Void Fix)](https://www.nexusmods.com/newvegas/mods/89861) | 3 | Fixes the empty void at the edge of some interiors. |
| 586 | [Vanilla Plus Terrain](https://www.nexusmods.com/newvegas/mods/92519) | 3 | Better-looking ground. |
| 587 | [Speed of Light](https://www.nexusmods.com/newvegas/mods/94734) | 3 | Better lamps and lights. |
| 588 | [TTW - Megaton Lighting Overhaul](https://www.nexusmods.com/newvegas/mods/79642) | 3 | Better Megaton lighting. |
| 589 | [Simple Interior Lighting Enhancement](https://www.nexusmods.com/newvegas/mods/71390) | 3 | Better lighting indoors. |
| 590 | [Afterglow -- Neon Illumination](https://www.nexusmods.com/newvegas/mods/83736) | 3 | Neon signs light their surroundings. |
| 591 | [Strip Cinematic Lighting Overhaul](https://www.nexusmods.com/newvegas/mods/86501) | 3 | The Strip lit like the intro film. |
| 592 | [Special FX](https://www.nexusmods.com/newvegas/mods/87817) | 3 | Better fire, smoke and sparks. |
| 593 | [SFX - Bad Touch Patch](https://www.nexusmods.com/newvegas/mods/87817) | 3 | Patch: those effects with the hazards mod. |
| 594 | [FO4 Enhanced Blood Textures Screen Blood Subtle](https://www.nexusmods.com/newvegas/mods/74067) | 3 | Better blood; also blood on the screen (subtle). A screen effect: the VR rule says off. |
| 595 | [Real Time Reflections - NVSE](https://www.nexusmods.com/newvegas/mods/82343) | 3 | Real-time reflections on shiny things. |
| 596 | [Baked Lighting for Queen Palm Trees](https://www.nexusmods.com/newvegas/mods/77239) | 3 | Christmas-lit palm trees glow. |
| 597 | [Climate Control NVSE - Longer Weather Transitions](https://www.nexusmods.com/newvegas/mods/77205) | 3 | Slower weather changes. |
| 598 | [Cloud Upgrade NVSE](https://www.nexusmods.com/newvegas/mods/79612) | 3 | Moving clouds on the horizon. |
| 599 | [Dusty Distance Redone](https://www.nexusmods.com/newvegas/mods/75183) | 3 | Dust haze in the distance. |
| 600 | [Lucky 38 Lighting Overhaul](https://www.nexusmods.com/newvegas/mods/95878) | 3 | Better Lucky 38 lighting. |
| 601 | It Never Gets Old VR Weathers | 3 | The list's own weather settings. |
| 602 | [Weathers Revised](https://www.nexusmods.com/newvegas/mods/83861) | 3 | Every weather reworked: colours, light, glare. |
| 603 | [Interior Rain](https://www.nexusmods.com/newvegas/mods/79656) | 3 | Rain sounds indoors. |
| 604 | [3D Rain](https://www.nexusmods.com/newvegas/mods/79652) | 3 | 3D raindrops. |
| 605 | [3D Rain - SFX Patch](https://www.nexusmods.com/newvegas/mods/87817) | 3 | Patch: 3D rain with the effects pack. |
| 606 | [Climate Control - Rain](https://www.nexusmods.com/newvegas/mods/79661) | 3 | Rain fixes and new rain sounds. |
| 607 | [Lumen - Ambient Lighting](https://www.nexusmods.com/newvegas/mods/81060) | 3 | Lamps and glowing things give real light. |
| 608 | [Lumen - Physically Based Beverages Patch](https://www.nexusmods.com/newvegas/mods/81060) | 3 | Patch: that light with the better drinks. |
| 609 | [SFX - Lumen Patch](https://www.nexusmods.com/newvegas/mods/87817) | 3 | Patch: that light with the effects pack. |

## Late Loaders (5)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 610 | [Consistent Pip-boy Icons Patches](https://www.nexusmods.com/newvegas/mods/65046) | 8b | Icon patches loaded last. |
| 611 | [It Never Gets Old VR Configs](https://www.nexusmods.com/newvegas/mods/79547) | 1 | The list's own settings files for the extenders (needed even at rung 1). |
| 612 | [It Never Gets Old VR Terrain LOD](https://www.nexusmods.com/newvegas/mods/79547) | 3 | The list's own generated far-away land. |
| 613 | [It Never Gets Old VR Object LOD](https://www.nexusmods.com/newvegas/mods/79547) | 3 | The list's own generated far-away objects (the big horizon pack, 3.8 GB). |
| 614 | It Never Gets Old VR Conflict Resolution Patch | 8b | The list's own patch that settles clashes between mods. Loaded last. |

## Optional Mods (3)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 615 | [Tale of Two Wastelands Quick Start](https://www.nexusmods.com/newvegas/mods/65937) | off | Skip the Vault 101 tutorial (optional, off). |
| 616 | [DXVK](https://www.nexusmods.com/newvegas/mods/79299) | off | Another way of drawing the game, for slow PCs (optional, off; not with TTWVR). |
| 617 | [Soft-Lock Aim-Assist](https://www.nexusmods.com/newvegas/mods/80202) | 8c | Aim assist for controllers (optional, on). |

## Lod Gen (Leave Disabled) (4)

| # | Mod | Rung | What it does |
| --- | --- | --- | --- |
| 618 | [High Priority Core](https://www.nexusmods.com/newvegas/mods/88898) | off | Tool only, used when building the far view; stays off. |
| 619 | [High Priority Trees - Vanilla](https://www.nexusmods.com/newvegas/mods/88898) | off | Tool only, stays off. |
| 620 | [High Priority LOD - TTW](https://www.nexusmods.com/newvegas/mods/88898) | off | Tool only, stays off. |
| 621 | [Lucky 38 Mojave View LOD plugin](https://www.nexusmods.com/newvegas/mods/96444) | off | Tool only, stays off. |
