# Every tree and bush to give swaying branches (FO-024)

**Status 2026-12-27: every leafy kind is done** (103 kinds, 46,704 copies; the list with every kind left out and why: `tools/sway_trees/trees.tsv`; `modding-notes/2026-12-27b-all-leafy-trees-and-the-still-twin.md`). Open: the 59 kinds without leaves (FO-097). The Blender route below was replaced by joints inside the mesh, made by our own tools.

Made 2026-12-08 from the `TTW VR - MCP` load order (27 plugins: the base game, both DLC sets, TTW, YUP, the far-view plugins, Vurt's WFO and the TTW DC Flora Overhaul Forested Edition), by reading every still object's and tree record's winning model and counting every placed copy (deleted ones left out). Tefa, 2026-12-08: "can you get all the trees that need doing that for FO3 and NV, and that will be our next job however long that takes". **A mod added later to the list that brings its own trees adds rows: run the list again** (`tools/tree_list.py`, then `tools/tree_md.py`).

How each is done (route 3, chosen 2026-12-08): in Blender, together, the branch part of the model is cut into its branches, each with its pivot where it meets the trunk; our in-game add-on sways each branch a little every frame on its own uneven rhythm. The first one is a trial on one Forested Edition pine (see the board).

**217 models, 61676 placed copies** (FO3 side 49229, NV side 10108, added by flora mods 2339). FO3 = placed by Fallout3.esm and its DLC, NV = by FalloutNV.esm and its DLC, mods = placed by a mod's own plugin (Vurt's WFO, the Forested Edition, TTW).

Left out: the engine's own SpeedTree plants (WastelandShrub01.spt, WastelandUndergrowth01.spt, EuonymusBush01.spt, Pine01.spt, OasisElm01.spt, WhiteOak01.spt, OasisElm02.spt, Sycamore01.spt, SugarMaple01.spt: 62638 placed copies), which most likely flutter their leaves but do not sway their branches `[hypothesis]` (/gr 2026-12-12, `external-research/topics/2026-12-12-how-others-made-fnv-trees-sway.md`; look at one in the game once). Strength and direction for our own sway can be read from the game's `Sky` (wind speed and angle); cacti, agave, stumps, logs, planters, poles and far-view (LOD) models.

| # | model | FO3 | NV | mods | running share | record(s) |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| 1 | `Landscape\Trees\TreeDead01DC.NIF` | 8401 | 0 | 14 | 14 % | VurtsTreeDead01 flora overhaul.esp:008692 (flora overhaul.esp) |
| 2 | `Landscape\Trees\TreeWastelandEvergreen03DC.NIF` | 8007 | 0 | 0 | 27 % | VurtsTreeWastelandEvergreen03 flora overhaul.esp:008699 (flora overhaul.esp) |
| 3 | `Landscape\Trees\TreeDead03DC.NIF` | 7988 | 0 | 0 | 40 % | VurtsTreeDead03 flora overhaul.esp:008695 (flora overhaul.esp) |
| 4 | `Landscape\Trees\TreeDead02DC.NIF` | 6117 | 0 | 11 | 50 % | VurtsTreeDead02 flora overhaul.esp:008694 (flora overhaul.esp) |
| 5 | `Landscape\Trees\TreeDead04DC.NIF` | 3900 | 0 | 2 | 56 % | VurtsTreeDead04 flora overhaul.esp:008696 (flora overhaul.esp) |
| 6 | `Landscape\Trees\TreeDead05DC.NIF` | 3699 | 0 | 11 | 62 % | VurtsTreeDead05 flora overhaul.esp:008697 (flora overhaul.esp) |
| 7 | `Landscape\Trees\TreeWastelandHardwood01.NIF` | 2673 | 40 | 8 | 66 % | TreeHardwoodPebblesDirt01 falloutnv.esm:086998 (vnv lod plugins.esp); TreeHardwoodMudDirt01 falloutnv.esm:08FFC3 (vnv lod plugins.esp); TreeWastelandHardwood01 fallout3.esm:057ADC (highprioritylod_ttw.esp) |
| 8 | `landscape\trees\YuccaCNV.NIF` | 0 | 1444 | 0 | 69 % | YuccaCNV falloutnv.esm:0E8B32 (vnv lod plugins.esp) |
| 9 | `Landscape\Trees\DLCAnchTreeWastelandEvergreen01.NIF` | 1398 | 0 | 0 | 71 % | DLCAnchTreeWastelandEvergreen01 anchorage.esm:002DA3 (highprioritylod_ttw.esp) |
| 10 | `Landscape\trees\yuccaanv.nif` | 0 | 1223 | 2 | 73 % | YuccaANV falloutnv.esm:0E8A9B (vnv lod plugins.esp); YuccaANVKopie vurt's wfo.esm:02D398 (vurt's wfo.esm) |
| 11 | `Landscape\Trees\TreeWastelandEvergreen04DC.NIF` | 1209 | 0 | 0 | 75 % | VurtsTreeWastelandEvergreen04 flora overhaul.esp:00869A (flora overhaul.esp) |
| 12 | `landscape\trees\YuccaBNV.NIF` | 0 | 1050 | 0 | 77 % | YuccaBNV falloutnv.esm:0E8AA1 (vnv lod plugins.esp) |
| 13 | `Landscape\DLC04\Trees\DLC04SwampTree03Canopy.NIF` | 635 | 0 | 0 | 78 % | DLC04SwampTree03Canopy pointlookout.esm:008112 (highprioritylod_ttw.esp) |
| 14 | `Landscape\DLC04\Trees\DLC04Tree02.NIF` | 594 | 0 | 0 | 79 % | DLC04Tree02 pointlookout.esm:003DA3 (taleoftwowastelands.esm) |
| 15 | `landscape\trees\treejoshANV.nif` | 0 | 554 | 34 | 79 % | TreeJoshANV falloutnv.esm:08D47C (vnv lod plugins.esp) |
| 16 | `Landscape\Trees\WastelandHedgerow01.NIF` | 571 | 3 | 6 | 80 % | WastelandHedgerow01Free falloutnv.esm:0A7952 (highprioritylod.esp) |
| 17 | `landscape\trees\NVBananaYuccaWithered.NIF` | 0 | 445 | 0 | 81 % | NVBananaYuccaWithered falloutnv.esm:0EAC9B (vnv lod plugins.esp) |
| 18 | `Landscape\Trees\WastelandHedgerow02.NIF` | 402 | 13 | 25 | 82 % | WastelandHedgerow02Center falloutnv.esm:0A851E (highprioritylod.esp) |
| 19 | `landscape\trees\NVHoneyMesquiteWithered.NIF` | 0 | 438 | 0 | 83 % | NVHoneyMesquiteWithered falloutnv.esm:0EACA2 (vnv lod plugins.esp) |
| 20 | `landscape\trees\treejoshDNV.nif` | 0 | 377 | 0 | 83 % | TreeJoshDNV falloutnv.esm:08D47F (vnv lod plugins.esp) |
| 21 | `trees\NV_JTown_Trees\NV_RedCed02.nif` | 0 | 306 | 33 | 84 % | NVRedCed02 falloutnv.esm:1479DF (falloutnv.esm) |
| 22 | `Landscape\DLC04\Trees\DLC04SwampTree01.NIF` | 331 | 0 | 0 | 84 % | DLC04SwampTree01 pointlookout.esm:006440 (highprioritylod_ttw.esp) |
| 23 | `Landscape\DLC04\Trees\DLC04SwampTree03.NIF` | 328 | 0 | 0 | 85 % | DLC04SwampTree03 pointlookout.esm:00644C (highprioritylod_ttw.esp) |
| 24 | `Landscape\DLC04\Trees\DLC04SwampTree02.NIF` | 318 | 0 | 0 | 85 % | DLC04SwampTree02 pointlookout.esm:006449 (highprioritylod_ttw.esp) |
| 25 | `Landscape\Trees\TreeWastelandHardwood02.NIF` | 307 | 1 | 1 | 86 % | TreeWastelandHardwood02 falloutnv.esm:05DAC9 (vnv lod plugins.esp); TreeWastelandHardwood02 flora overhaul.esp:008698 (flora overhaul.esp) |
| 26 | `NVDLC02\landscape\trees\NVDLC02BushZVA01LeavesOnly.NIF` | 0 | 299 | 0 | 86 % | NVDLC02BushA01LeavesOnly honesthearts.esm:00A2DE (vnv lod plugins.esp) |
| 27 | `landscape\trees\treejoshCNV.nif` | 0 | 285 | 6 | 87 % | TreeJoshCNV falloutnv.esm:08D47E (vnv lod plugins.esp) |
| 28 | `Landscape\DLC04\Trees\DLC04SwampTree01Canopy.NIF` | 291 | 0 | 0 | 87 % | DLC04SwampTree01Canopy pointlookout.esm:00810C (highprioritylod_ttw.esp) |
| 29 | `Landscape\Trees\TreeWastelandEvergreen01.NIF` | 287 | 0 | 0 | 88 % | TreeWastelandEvergreen01 fallout3.esm:077CC7 (highprioritylod_ttw.esp); TreeCanyonWastelandEvergreen01 fallout3.esm:081A1B (highprioritylod_ttw.esp) |
| 30 | `trees\NV_JTown_Trees\NV_RedCed03.nif` | 0 | 271 | 0 | 88 % | NVRedCed03 falloutnv.esm:1479E0 (falloutnv.esm) |
| 31 | `landscape\trees\treejoshBNV.nif` | 0 | 267 | 0 | 89 % | TreeJoshBNV falloutnv.esm:08D47D (vnv lod plugins.esp) |
| 32 | `trees\NV_JTown_Trees\NV_RedCed01.nif` | 0 | 263 | 1 | 89 % | NVRedCed01 falloutnv.esm:1479DE (falloutnv.esm) |
| 33 | `Landscape\DLC04\Trees\DLC04Tree01.NIF` | 248 | 0 | 0 | 89 % | DLC04Tree01 pointlookout.esm:002B8B (taleoftwowastelands.esm); DLC04Tree01Lichen pointlookout.esm:00457F (pointlookout.esm); DLC04Tree01DirtGrass pointlookout.esm:004943 (pointlookout.esm) |
| 34 | `Landscape\Trees\WastelandHedgerow03.NIF` | 204 | 3 | 14 | 90 % | WastelandHedgerow03EndR falloutnv.esm:0A851D (highprioritylod.esp) |
| 35 | `Landscape\DLC04\Trees\DLC04SwampTree02Canopy.NIF` | 210 | 0 | 0 | 90 % | DLC04SwampTree02Canopy pointlookout.esm:008110 (highprioritylod_ttw.esp) |
| 36 | `Landscape\Trees\WastelandHedgerow04.NIF` | 189 | 2 | 12 | 90 % | WastelandHedgerow04EndL falloutnv.esm:0A851C (highprioritylod.esp) |
| 37 | `Landscape\DLC04\Trees\DLC04TreeDead04.NIF` | 179 | 0 | 0 | 91 % | DLC04TreeDead04 pointlookout.esm:00E776 (taleoftwowastelands.esm) |
| 38 | `Landscape\trees\vurt_mojavebush.nif` | 0 | 0 | 172 | 91 % | vurtmojavebush vurt's wfo.esm:00B440 (vurt's wfo.esm) |
| 39 | `Landscape\DLC04\Trees\DLC04SwampCanopy01.NIF` | 170 | 0 | 0 | 91 % | DLC04SwampCanopy01 pointlookout.esm:00644F (highprioritylod_ttw.esp) |
| 40 | `landscape\TREES\vurt_bushpine.nif` | 0 | 0 | 169 | 92 % | vurtbushpine vurt's wfo.esm:01A33D (vurt's wfo.esm) |
| 41 | `Landscape\DLC04\Trees\DLC04TreeDead02.NIF` | 153 | 0 | 0 | 92 % | DLC04TreeDead02 pointlookout.esm:00E774 (taleoftwowastelands.esm) |
| 42 | `landscape\trees\treejoshENV.nif` | 0 | 126 | 1 | 92 % | TreeJoshENV falloutnv.esm:08D480 (vnv lod plugins.esp) |
| 43 | `landscape\TREES\vurt_creosote.nif` | 0 | 0 | 125 | 92 % | vurtcreosoteA vurt's wfo.esm:01B24C (vurt's wfo.esm) |
| 44 | `trees\NV_JTown_Trees\NV_EuroAspen02.nif` | 0 | 111 | 0 | 92 % | NVEuroAspen02 falloutnv.esm:1479DC (vnv lod plugins.esp) |
| 45 | `Landscape\Trees\TreeWastelandEvergreen02.NIF` | 103 | 0 | 0 | 93 % | TreeWastelandEvergreen02 fallout3.esm:07DF79 (highprioritylod_ttw.esp) |
| 46 | `Landscape\Trees\TreeDead02.NIF` | 0 | 95 | 0 | 93 % | TreeDead02 falloutnv.esm:015448 (highprioritylod.esp) |
| 47 | `Landscape\Trees\TreeDead01.NIF` | 0 | 92 | 0 | 93 % | TreeDead01 falloutnv.esm:015445 (highprioritylod.esp) |
| 48 | `Landscape\Trees\TreeDead03.NIF` | 0 | 92 | 0 | 93 % | TreeDead03 falloutnv.esm:0155A9 (highprioritylod.esp) |
| 49 | `landscape\TREES\Vurt_UtahJuniper03.nif` | 0 | 0 | 90 | 93 % | VurtUtahJuniperC vurt's wfo.esm:0027F3 (vurt's wfo.esm) |
| 50 | `NVDLC02\landscape\trees\NVDLC02TreeZVA3.NIF` | 0 | 88 | 0 | 93 % | NVDLC02TreeA3 honesthearts.esm:00883E (honesthearts.esm) |
| 51 | `NVDLC02\landscape\trees\NVDLC02_RedCedZV01.NIF` | 0 | 86 | 0 | 93 % | NVDLC02RedCedZV01 honesthearts.esm:00F17B (honesthearts.esm) |
| 52 | `Landscape\Trees\TreeDead05.NIF` | 0 | 82 | 1 | 94 % | TreeDead05 falloutnv.esm:0155AD (highprioritylod.esp) |
| 53 | `trees\NV_JTown_Trees\NV_EuroAspen03.nif` | 0 | 83 | 0 | 94 % | NVEuroAspen03 falloutnv.esm:1479DD (vnv lod plugins.esp) |
| 54 | `landscape\TREES\vurt_babypine.nif` | 0 | 0 | 81 | 94 % | vurtbabypineA vurt's wfo.esm:01A919 (vurt's wfo.esm) |
| 55 | `Landscape\Trees\TreeDead04.NIF` | 0 | 80 | 0 | 94 % | TreeDead04 falloutnv.esm:0155AB (highprioritylod.esp) |
| 56 | `landscape\TREES\vurt_creosote2.nif` | 0 | 0 | 80 | 94 % | vurtcreosoteB vurt's wfo.esm:01B57C (vurt's wfo.esm) |
| 57 | `NVDLC02\landscape\trees\NVDLC02TreeZVA2.NIF` | 0 | 77 | 0 | 94 % | NVDLC02TreeA2 honesthearts.esm:00883D (honesthearts.esm) |
| 58 | `trees\NV_JTown_Trees\NV_EuroAspen01.nif` | 0 | 61 | 13 | 94 % | NVEuroAspen01 falloutnv.esm:1479DB (vnv lod plugins.esp) |
| 59 | `landscape\TREES\Vurt_UtahJuniper.nif` | 0 | 0 | 74 | 94 % | VurtUtahJuniperA vurt's wfo.esm:000AEC (vurt's wfo.esm) |
| 60 | `NVDLC02\landscape\trees\NVDLC02_RedCedZV02.NIF` | 0 | 72 | 0 | 95 % | NVDLC02RedCedZV02 honesthearts.esm:00F17C (honesthearts.esm) |
| 61 | `landscape\trees\NVCoyoteTobaccoWithered.NIF` | 0 | 69 | 0 | 95 % | NVCoyoteTobaccoWithered falloutnv.esm:0EAC9E (vnv lod plugins.esp) |
| 62 | `landscape\TREES\vurt_bushpine2.nif` | 0 | 0 | 68 | 95 % | vurtbushpine2 vurt's wfo.esm:01A622 (vurt's wfo.esm) |
| 63 | `landscape\TREES\vurt_VelvetAsh01.nif` | 0 | 0 | 66 | 95 % | vurtVelvetAsh vurt's wfo.esm:000AEE (vurt's wfo.esm) |
| 64 | `NVDLC02\landscape\trees\NVDLC02TreeZVA1.NIF` | 0 | 65 | 0 | 95 % | NVDLC02TreeA1 honesthearts.esm:00883C (honesthearts.esm) |
| 65 | `landscape\TREES\v_reeds.nif` | 0 | 0 | 65 | 95 % | vreedsA vurt's wfo.esm:0185FA (vurt's wfo.esm) |
| 66 | `NVDLC02\landscape\trees\NVDLC02TreeZVA4.NIF` | 0 | 60 | 0 | 95 % | NVDLC02TreeA4 honesthearts.esm:00883F (honesthearts.esm) |
| 67 | `NVDLC02\landscape\trees\NVDLC02BushEVA01LeavesOnly.NIF` | 0 | 60 | 0 | 95 % | NVDLC02BushEVA01LeavesOnly honesthearts.esm:00F16F (vnv lod plugins.esp) |
| 68 | `landscape\trees\NVQueenPalm01.NIF` | 0 | 58 | 1 | 95 % | NVQueenPalm01 falloutnv.esm:111D9D (vnv lod plugins.esp) |
| 69 | `landscape\trees\vurt_Juniper01.nif` | 0 | 0 | 59 | 95 % | vurtJuniper01 vurt's wfo.esm:014748 (vurt's wfo.esm) |
| 70 | `landscape\TREES\Vurt_desertdeadtree.nif` | 0 | 0 | 57 | 96 % | Vurtdesertdeadtree vurt's wfo.esm:00981D (vurt's wfo.esm) |
| 71 | `landscape\trees\NVItalianCypress01.NIF` | 0 | 55 | 0 | 96 % | NVItalianCypress01 falloutnv.esm:116B68 (vnv lod plugins.esp) |
| 72 | `Landscape\Trees\TreeWallOasis02.NIF` | 52 | 0 | 0 | 96 % | TreeWallOasis02 fallout3.esm:02F6A4 (highprioritylod_ttw.esp) |
| 73 | `landscape\trees\NVBananaYuccaPicked.NIF` | 0 | 50 | 0 | 96 % | NVBananaYuccaPicked falloutnv.esm:0EAC9A (vnv lod plugins.esp) |
| 74 | `landscape\TREES\vurt_Jtree02.nif` | 0 | 0 | 50 | 96 % | vurtJtreeB vurt's wfo.esm:003732 (vurt's wfo.esm) |
| 75 | `trees\NV_JTown_Trees\NV_WestJuniper02.nif` | 0 | 49 | 0 | 96 % | NVWestJuniper02 falloutnv.esm:1479E2 (vnv lod plugins.esp) |
| 76 | `landscape\TREES\vurt_BranchyYucca01.nif` | 0 | 0 | 49 | 96 % | vurtBranchyYuccaA vurt's wfo.esm:00B720 (vurt's wfo.esm) |
| 77 | `Landscape\DLC04\Trees\DLC04TreeE03.NIF` | 48 | 0 | 0 | 96 % | DLC04TreeE03 pointlookout.esm:00E777 (taleoftwowastelands.esm) |
| 78 | `Landscape\Trees\TreeWallOasis01.NIF` | 47 | 0 | 0 | 96 % | TreeWallOasis01 fallout3.esm:026679 (highprioritylod_ttw.esp) |
| 79 | `trees\NV_JTown_Trees\NV_WestJuniper01.nif` | 0 | 38 | 6 | 96 % | NVWestJuniper01 falloutnv.esm:1479E1 (vnv lod plugins.esp) |
| 80 | `landscape\trees\NVHoneyMesquitePicked.NIF` | 0 | 43 | 0 | 96 % | NVHoneyMesquitePicked falloutnv.esm:0EACA0 (vnv lod plugins.esp) |
| 81 | `NVDLC02\landscape\trees\NVDLC02TreeZVA5.NIF` | 0 | 42 | 0 | 96 % | NVDLC02TreeA5 honesthearts.esm:008840 (honesthearts.esm) |
| 82 | `landscape\TREES\vurt_BranchyYucca02.nif` | 0 | 0 | 42 | 97 % | vurtBranchyYuccaB vurt's wfo.esm:00B721 (vurt's wfo.esm) |
| 83 | `NVDLC02\landscape\trees\NVDLC02TreeZVA6.NIF` | 0 | 41 | 0 | 97 % | NVDLC02TreeA6 honesthearts.esm:008841 (honesthearts.esm) |
| 84 | `NVDLC02\landscape\trees\NVDLC02TreeZVB1.NIF` | 0 | 41 | 0 | 97 % | NVDLC02TreeB1 honesthearts.esm:008842 (honesthearts.esm) |
| 85 | `Landscape\DLC04\Trees\DLC04TreeH01.NIF` | 41 | 0 | 0 | 97 % | DLC04TreeH01 pointlookout.esm:00E779 (taleoftwowastelands.esm) |
| 86 | `landscape\trees\NVFicus01.NIF` | 0 | 40 | 0 | 97 % | NVFicus01 falloutnv.esm:116B60 (vnv lod plugins.esp) |
| 87 | `NVDLC02\landscape\trees\NVDLC02_RedCedZV03.NIF` | 0 | 40 | 0 | 97 % | NVDLC02RedCedZV03 honesthearts.esm:00F17D (honesthearts.esm) |
| 88 | `Landscape\DLC04\Trees\DLC04TreeDead03.NIF` | 40 | 0 | 0 | 97 % | DLC04TreeDead03 pointlookout.esm:00E775 (taleoftwowastelands.esm) |
| 89 | `landscape\TREES\Vurt_UtahJuniper02.nif` | 0 | 0 | 40 | 97 % | VurtUtahJuniperB vurt's wfo.esm:000AED (vurt's wfo.esm) |
| 90 | `landscape\TREES\Vurt_deadtree01.nif` | 0 | 0 | 39 | 97 % | VurtdeadtreeA vurt's wfo.esm:002ADF (vurt's wfo.esm) |
| 91 | `Landscape\Trees\TreeWastelandEvergreen03.NIF` | 0 | 35 | 1 | 97 % | TreeWastelandEvergreen03 falloutnv.esm:07DF7A (vnv lod plugins.esp) |
| 92 | `NVDLC03\Landscape\Trees\NVDLC03LeavesLow.NIF` | 0 | 36 | 0 | 97 % | NVDLC03LeavesLow oldworldblues.esm:012A19 (oldworldblues.esm) |
| 93 | `landscape\TREES\vurt_thinpinedead.nif` | 0 | 0 | 35 | 97 % | vurtthinpinedead vurt's wfo.esm:00F7FA (vurt's wfo.esm) |
| 94 | `landscape\TREES\vurt_gnarlpine.nif` | 0 | 0 | 35 | 97 % | vurtgnarlpine vurt's wfo.esm:019D69 (vurt's wfo.esm) |
| 95 | `Landscape\Trees\TreeWastelandEvergreen04.NIF` | 0 | 34 | 0 | 97 % | TreeWastelandEvergreen04 falloutnv.esm:07DF7B (vnv lod plugins.esp) |
| 96 | `landscape\TREES\v_reeds2.nif` | 0 | 0 | 34 | 97 % | vreedsB vurt's wfo.esm:018BEE (vurt's wfo.esm) |
| 97 | `NVDLC02\landscape\trees\NVDLC02BushZVA02LeavesOnly.NIF` | 0 | 33 | 0 | 97 % | NVDLC02BushA02LeavesOnly honesthearts.esm:00A2DF (vnv lod plugins.esp) |
| 98 | `landscape\TREES\Vurt_MojavePine3.nif` | 0 | 0 | 33 | 97 % | VurtMojavePineC vurt's wfo.esm:00E037 (vurt's wfo.esm) |
| 99 | `NVDLC02\landscape\trees\NVDLC02TreeZVF3.NIF` | 0 | 32 | 0 | 98 % | NVDLC02TreeF3 honesthearts.esm:00AACB (honesthearts.esm) |
| 100 | `landscape\TREES\vurt_thinpine.nif` | 0 | 0 | 32 | 98 % | vurtthinpine vurt's wfo.esm:00B157 (vurt's wfo.esm) |
| 101 | `landscape\TREES\vurt_BranchyYucca03.nif` | 0 | 0 | 32 | 98 % | vurtBranchyYuccaC vurt's wfo.esm:00B722 (vurt's wfo.esm) |
| 102 | `landscape\TREES\Vurt_BristleConeBent.nif` | 0 | 0 | 32 | 98 % | VurtBristleConeBent vurt's wfo.esm:00FADB (vurt's wfo.esm) |
| 103 | `NVDLC02\landscape\trees\NVDLC02TreeZVF1.NIF` | 0 | 31 | 0 | 98 % | NVDLC02TreeF1 honesthearts.esm:00AAC9 (honesthearts.esm) |
| 104 | `NVDLC02\landscape\trees\NVDLC02TreeZVF2.NIF` | 0 | 31 | 0 | 98 % | NVDLC02TreeF2 honesthearts.esm:00AACA (honesthearts.esm) |
| 105 | `landscape\TREES\Vurt_BurnedDeadPine.nif` | 0 | 0 | 31 | 98 % | VurtBurnedDeadPine vurt's wfo.esm:00FAE2 (vurt's wfo.esm) |
| 106 | `trees\NV_JTown_Trees\NV_WestJuniper03.nif` | 0 | 28 | 2 | 98 % | NVWestJuniper03 falloutnv.esm:1479E3 (vnv lod plugins.esp) |
| 107 | `landscape\TREES\Vurt_deadtree03.nif` | 0 | 0 | 30 | 98 % | VurtdeadtreeC vurt's wfo.esm:002AE5 (vurt's wfo.esm) |
| 108 | `landscape\TREES\Vurt_deadtree02.nif` | 0 | 0 | 29 | 98 % | VurtdeadtreeB vurt's wfo.esm:002ADE (vurt's wfo.esm) |
| 109 | `landscape\TREES\Vurt_deadtree04.nif` | 0 | 0 | 29 | 98 % | VurtdeadtreeD vurt's wfo.esm:002AE0 (vurt's wfo.esm) |
| 110 | `NVDLC02\landscape\trees\NVDLC02BushEVA02LeavesOnly.NIF` | 0 | 28 | 0 | 98 % | NVDLC02BushEVA02LeavesOnly honesthearts.esm:00F170 (vnv lod plugins.esp) |
| 111 | `NVDLC02\landscape\trees\NVDLC02_RedCedM01.NIF` | 0 | 28 | 0 | 98 % | NVDLC02RedCedM01 honesthearts.esm:00F178 (honesthearts.esm) |
| 112 | `NVDLC02\landscape\trees\NVDLC02TreeZVB4.NIF` | 0 | 27 | 0 | 98 % | NVDLC02TreeB4 honesthearts.esm:008845 (honesthearts.esm) |
| 113 | `landscape\TREES\vurt_deadpine.nif` | 0 | 0 | 27 | 98 % | vurtdeadpine vurt's wfo.esm:0037FC (vurt's wfo.esm) |
| 114 | `trees\nv_Jtown_trees\nv_mojavejuniper.nif` | 0 | 0 | 27 | 98 % | nvmojavejuniper vurt's wfo.esm:00760C (vurt's wfo.esm) |
| 115 | `NVDLC02\landscape\trees\NVDLC02TreeZVB2.NIF` | 0 | 26 | 0 | 98 % | NVDLC02TreeB2 honesthearts.esm:008843 (honesthearts.esm) |
| 116 | `landscape\TREES\vurt_FCottonwood02.nif` | 0 | 0 | 25 | 98 % | vurtFCottonwoodB vurt's wfo.esm:001ED7 (vurt's wfo.esm) |
| 117 | `landscape\TREES\vurt_despine.nif` | 0 | 0 | 25 | 98 % | vurtdespine vurt's wfo.esm:016647 (vurt's wfo.esm) |
| 118 | `landscape\TREES\vurt_babypine2.nif` | 0 | 0 | 25 | 98 % | vurtbabypineB vurt's wfo.esm:01AF5D (vurt's wfo.esm) |
| 119 | `landscape\TREES\Vurt_deadtrees.nif` | 0 | 0 | 24 | 98 % | Vurtdeadtrees vurt's wfo.esm:006194 (vurt's wfo.esm) |
| 120 | `landscape\TREES\Vurt_MojavePine2.nif` | 0 | 0 | 24 | 98 % | VurtMojavePineB vurt's wfo.esm:00DA79 (vurt's wfo.esm) |
| 121 | `landscape\TREES\vurt_branchydeadpine.nif` | 0 | 0 | 24 | 99 % | vurtbranchydeadpine vurt's wfo.esm:00FADD (vurt's wfo.esm) |
| 122 | `landscape\trees\NVSassafrasDead04.NIF` | 0 | 22 | 0 | 99 % | NVSassafrasDead04 falloutnv.esm:116B71 (vnv lod plugins.esp) |
| 123 | `NVDLC02\landscape\trees\NVDLC02TreeZVB3.NIF` | 0 | 22 | 0 | 99 % | NVDLC02TreeB3 honesthearts.esm:008844 (honesthearts.esm) |
| 124 | `NVDLC02\landscape\trees\NVDLC02TreeZVG1.NIF` | 0 | 22 | 0 | 99 % | NVDLC02TreeG1 honesthearts.esm:00AACC (honesthearts.esm) |
| 125 | `landscape\TREES\vurt_cacti01.nif` | 0 | 0 | 22 | 99 % | vurtcactiB vurt's wfo.esm:0174DD (vurt's wfo.esm) |
| 126 | `landscape\trees\NVSagoPalm01.NIF` | 0 | 21 | 0 | 99 % | NVSagoPalm01 falloutnv.esm:111DA2 (vnv lod plugins.esp) |
| 127 | `NVDLC02\landscape\trees\NVDLC02TreeZVB6.NIF` | 0 | 21 | 0 | 99 % | NVDLC02TreeB6 honesthearts.esm:008847 (honesthearts.esm) |
| 128 | `Landscape\Trees\TreeWallOasis03.NIF` | 21 | 0 | 0 | 99 % | TreeWallOasis03 fallout3.esm:0A7895 (highprioritylod_ttw.esp) |
| 129 | `landscape\TREES\vurt_SingleLeafPine.nif` | 0 | 0 | 21 | 99 % | vurtSingleLeafPine vurt's wfo.esm:000AEB (vurt's wfo.esm) |
| 130 | `landscape\trees\NVSassafrasDead02.NIF` | 0 | 20 | 0 | 99 % | NVSassafrasDead02 falloutnv.esm:116B6F (vnv lod plugins.esp) |
| 131 | `NVDLC02\landscape\trees\NVDLC02TreeZVB5.NIF` | 0 | 20 | 0 | 99 % | NVDLC02TreeB5 honesthearts.esm:008846 (honesthearts.esm) |
| 132 | `NVDLC02\landscape\trees\NVDLC02BushMA01LeavesOnly.NIF` | 0 | 20 | 0 | 99 % | NVDLC02BushMA01LeavesOnly honesthearts.esm:00F171 (vnv lod plugins.esp) |
| 133 | `NVDLC02\landscape\trees\NVDLC02_RedCedM03.NIF` | 0 | 20 | 0 | 99 % | NVDLC02RedCedM03 honesthearts.esm:00F17A (honesthearts.esm) |
| 134 | `landscape\trees\NVSassafrasDead01.NIF` | 0 | 19 | 0 | 99 % | NVSassafrasDead01 falloutnv.esm:116B6E (vnv lod plugins.esp) |
| 135 | `landscape\trees\NVFicus02.NIF` | 0 | 18 | 0 | 99 % | NVFicus02 falloutnv.esm:116B61 (vnv lod plugins.esp) |
| 136 | `landscape\trees\NVSassafrasDead03.NIF` | 0 | 18 | 0 | 99 % | NVSassafrasDead03 falloutnv.esm:116B70 (vnv lod plugins.esp) |
| 137 | `NVDLC02\landscape\trees\NVDLC02_RedCedM02.NIF` | 0 | 18 | 0 | 99 % | NVDLC02RedCedM02 honesthearts.esm:00F179 (honesthearts.esm) |
| 138 | `landscape\trees\Vurt_StrPine.nif` | 0 | 0 | 18 | 99 % | VurtStraightPine vurt's wfo.esm:013E9B (vurt's wfo.esm) |
| 139 | `landscape\TREES\v_reeds3.nif` | 0 | 0 | 18 | 99 % | vreedsC vurt's wfo.esm:018C14 (vurt's wfo.esm) |
| 140 | `NVDLC02\landscape\trees\NVDLC02BushMA02LeavesOnly.NIF` | 0 | 17 | 0 | 99 % | NVDLC02BushMA02LeavesOnly honesthearts.esm:00F172 (vnv lod plugins.esp) |
| 141 | `Landscape\Trees\TreeWallOasis06.NIF` | 17 | 0 | 0 | 99 % | TreeWallOasis06 fallout3.esm:0A7898 (highprioritylod_ttw.esp) |
| 142 | `landscape\TREES\vurt_FCottonwood.nif` | 0 | 0 | 17 | 99 % | vurtFCottonwoodA vurt's wfo.esm:001ED5 (vurt's wfo.esm) |
| 143 | `landscape\trees\NVCoyoteTobaccoPicked.NIF` | 0 | 16 | 0 | 99 % | NVCoyoteTobaccoPicked falloutnv.esm:0EAC9D (vnv lod plugins.esp) |
| 144 | `landscape\trees\NVFicusDead02.NIF` | 0 | 16 | 0 | 99 % | NVFicusDead02 falloutnv.esm:116B63 (vnv lod plugins.esp) |
| 145 | `landscape\trees\NVSassafras01.NIF` | 0 | 16 | 0 | 99 % | NVSassafras01 falloutnv.esm:116B6C (vnv lod plugins.esp) |
| 146 | `Landscape\Trees\DLCAnchTreeWastelandHardwood01.NIF` | 15 | 0 | 0 | 99 % | DLCAnchTreeWastelandHardwood01 anchorage.esm:002DA2 (highprioritylod_ttw.esp) |
| 147 | `landscape\TREES\vurt_bristlecone3.nif` | 0 | 0 | 15 | 99 % | vurtbristleconeC vurt's wfo.esm:00CFE8 (vurt's wfo.esm) |
| 148 | `landscape\TREES\Vurt_Jtree04.nif` | 0 | 0 | 15 | 99 % | VurtJtreeD vurt's wfo.esm:012744 (vurt's wfo.esm) |
| 149 | `landscape\TREES\Vurt_DesertWillow.nif` | 0 | 0 | 14 | 99 % | VurtDesertWillowA vurt's wfo.esm:006D44 (vurt's wfo.esm) |
| 150 | `landscape\trees\NVSagoPalm02.NIF` | 0 | 13 | 0 | 99 % | NVSagoPalm02 falloutnv.esm:111DA3 (vnv lod plugins.esp) |
| 151 | `landscape\TREES\vurt_tallpine.nif` | 0 | 0 | 13 | 99 % | vurttallpine vurt's wfo.esm:014A2F (vurt's wfo.esm) |
| 152 | `Landscape\Trees\TreeWallOasis05.NIF` | 12 | 0 | 0 | 99 % | TreeWallOasis05 fallout3.esm:0A7897 (highprioritylod_ttw.esp) |
| 153 | `Landscape\DLC04\Trees\DLC04TreeE04.NIF` | 12 | 0 | 0 | 99 % | DLC04TreeE04 pointlookout.esm:00E778 (taleoftwowastelands.esm) |
| 154 | `landscape\TREES\Vurt_DesertWillow2.nif` | 0 | 0 | 12 | 99 % | VurtDesertWillowB vurt's wfo.esm:0097FD (vurt's wfo.esm) |
| 155 | `NVDLC02\landscape\trees\NVDLC02TreeEVB2.NIF` | 0 | 11 | 0 | 99 % | NVDLC02TreeEVB2 honesthearts.esm:00F163 (honesthearts.esm) |
| 156 | `NVDLC02\landscape\trees\NVDLC02TreeEVF2.NIF` | 0 | 11 | 0 | 100 % | NVDLC02TreeEVF2 honesthearts.esm:00F166 (honesthearts.esm) |
| 157 | `landscape\TREES\vurt_bristlecone.nif` | 0 | 0 | 11 | 100 % | vurtbristleconeA vurt's wfo.esm:00AB97 (vurt's wfo.esm) |
| 158 | `landscape\trees\NVDatePalm01.NIF` | 0 | 10 | 0 | 100 % | NVDatePalm01 falloutnv.esm:111DA0 (vnv lod plugins.esp) |
| 159 | `landscape\trees\NVQueenPalm01Lights.NIF` | 0 | 10 | 0 | 100 % | NVQueenPalm03Lights falloutnv.esm:11253B (vnv lod plugins.esp) |
| 160 | `landscape\trees\NVFicusDead01.NIF` | 0 | 9 | 1 | 100 % | NVFicusDead01 falloutnv.esm:116B62 (vnv lod plugins.esp) |
| 161 | `landscape\trees\NVItalianCypress02.NIF` | 0 | 10 | 0 | 100 % | NVItalianCypress02 falloutnv.esm:116B69 (vnv lod plugins.esp) |
| 162 | `NVDLC02\landscape\trees\NVDLC02TreeEVF1.NIF` | 0 | 10 | 0 | 100 % | NVDLC02TreeEVF1 honesthearts.esm:00F165 (honesthearts.esm) |
| 163 | `landscape\TREES\Vurt_deadtree05.nif` | 0 | 0 | 10 | 100 % | VurtdeadtreeE vurt's wfo.esm:006D2D (vurt's wfo.esm) |
| 164 | `landscape\trees\NVSassafras02.NIF` | 0 | 9 | 0 | 100 % | NVSassafras02 falloutnv.esm:116B6D (vnv lod plugins.esp) |
| 165 | `landscape\trees\NVSassafrasDead05.NIF` | 0 | 8 | 0 | 100 % | NVSassafrasDead05 falloutnv.esm:116B72 (vnv lod plugins.esp) |
| 166 | `NVDLC02\landscape\trees\NVDLC02TreeEVB1.NIF` | 0 | 8 | 0 | 100 % | NVDLC02TreeEVB1 honesthearts.esm:00F162 (honesthearts.esm) |
| 167 | `NVDLC02\landscape\trees\NVDLC02TreeEVB3.NIF` | 0 | 8 | 0 | 100 % | NVDLC02TreeEVB3 honesthearts.esm:00F164 (honesthearts.esm) |
| 168 | `NVDLC02\landscape\trees\NVDLC02TreeEVF3.NIF` | 0 | 8 | 0 | 100 % | NVDLC02TreeEVF3 honesthearts.esm:00F167 (honesthearts.esm) |
| 169 | `Landscape\Trees\TreeWallOasis04.NIF` | 8 | 0 | 0 | 100 % | TreeWallOasis04 fallout3.esm:0A7896 (highprioritylod_ttw.esp) |
| 170 | `landscape\TREES\Vurt_MojavePine.nif` | 0 | 0 | 8 | 100 % | VurtMojavePineA vurt's wfo.esm:004D11 (vurt's wfo.esm) |
| 171 | `landscape\TREES\vurt_bristlecone4.nif` | 0 | 0 | 8 | 100 % | vurtbristleconeD vurt's wfo.esm:0194CB (vurt's wfo.esm) |
| 172 | `landscape\trees\NVDatePalm02.NIF` | 0 | 7 | 0 | 100 % | NVDatePalm02 falloutnv.esm:111D9F (vnv lod plugins.esp) |
| 173 | `NVDLC02\landscape\trees\NVDLC02TreeZVI1.NIF` | 0 | 7 | 0 | 100 % | NVDLC02TreeI1 honesthearts.esm:00AAD2 (honesthearts.esm) |
| 174 | `landscape\TREES\vurt_Jtree01.nif` | 0 | 0 | 7 | 100 % | vurtJtreeA vurt's wfo.esm:010C85 (vurt's wfo.esm) |
| 175 | `landscape\trees\NVGreyBirch01.NIF` | 0 | 6 | 0 | 100 % | NVGreyBirch01 falloutnv.esm:116B64 (vnv lod plugins.esp) |
| 176 | `landscape\trees\NVGreyBirchDead01.NIF` | 0 | 2 | 4 | 100 % | NVGreyBirchDead01 falloutnv.esm:116B66 (vnv lod plugins.esp) |
| 177 | `NVDLC02\landscape\trees\NVDLC02TreeTMB3.NIF` | 0 | 6 | 0 | 100 % | NVDLC02TreeTMB3 honesthearts.esm:00F158 (honesthearts.esm) |
| 178 | `NVDLC02\landscape\trees\NVDLC02TreeTMF3.NIF` | 0 | 6 | 0 | 100 % | NVDLC02TreeTMF3 honesthearts.esm:00F15B (honesthearts.esm) |
| 179 | `landscape\TREES\vurt_branchybristle2.nif` | 0 | 0 | 6 | 100 % | vurtbranchybristle vurt's wfo.esm:00FAE7 (vurt's wfo.esm) |
| 180 | `landscape\TREES\Vurt_Jtree03.nif` | 0 | 0 | 6 | 100 % | VurtJtreeC vurt's wfo.esm:010C86 (vurt's wfo.esm) |
| 181 | `landscape\TREES\vurt_bristlecone6.nif` | 0 | 0 | 6 | 100 % | vurtbristleconeF vurt's wfo.esm:01D885 (vurt's wfo.esm) |
| 182 | `landscape\trees\NVGreyBirch02.NIF` | 0 | 5 | 0 | 100 % | NVGreyBirch02 falloutnv.esm:116B65 (vnv lod plugins.esp) |
| 183 | `NVDLC02\landscape\trees\NVDLC02TreeZVI3.NIF` | 0 | 5 | 0 | 100 % | NVDLC02TreeI3 honesthearts.esm:00AAD4 (honesthearts.esm) |
| 184 | `NVDLC02\landscape\trees\NVDLC02TreeEVG3.NIF` | 0 | 5 | 0 | 100 % | NVDLC02TreeEVG3 honesthearts.esm:00F2F9 (honesthearts.esm) |
| 185 | `landscape\trees\NVDatePalm03.NIF` | 0 | 4 | 0 | 100 % | NVDatePalm03 falloutnv.esm:111DA1 (vnv lod plugins.esp) |
| 186 | `NVDLC02\landscape\trees\NVDLC02TreeTMA1.NIF` | 0 | 4 | 0 | 100 % | NVDLC02TreeTMA1 honesthearts.esm:00F153 (honesthearts.esm) |
| 187 | `NVDLC02\landscape\trees\NVDLC02TreeTMA2.NIF` | 0 | 4 | 0 | 100 % | NVDLC02TreeTMA2 honesthearts.esm:00F154 (honesthearts.esm) |
| 188 | `NVDLC02\landscape\trees\NVDLC02_RedCedEV01.NIF` | 0 | 4 | 0 | 100 % | NVDLC02RedCedEV01 honesthearts.esm:00F175 (honesthearts.esm) |
| 189 | `NVDLC02\landscape\trees\NVDLC02TreeEVG2.NIF` | 0 | 4 | 0 | 100 % | NVDLC02TreeEVG2 honesthearts.esm:00F2F8 (honesthearts.esm) |
| 190 | `Landscape\DLC04\Trees\DLC04ViolinTree01.NIF` | 4 | 0 | 0 | 100 % | DLC04ViolinTree01 pointlookout.esm:00C050 (pointlookout.esm) |
| 191 | `landscape\TREES\Vurt_cacti05.nif` | 0 | 0 | 4 | 100 % | VurtcactiF vurt's wfo.esm:003AF5 (vurt's wfo.esm) |
| 192 | `landscape\TREES\vurt_bristlecone5.nif` | 0 | 0 | 4 | 100 % | vurtbristleconeE vurt's wfo.esm:0197AA (vurt's wfo.esm) |
| 193 | `Landscape\trees\vurt_CY_tree.nif` | 0 | 0 | 4 | 100 % | vurtCYtree flora overhaul.esp:00867D (flora overhaul.esp) |
| 194 | `landscape\trees\NVGreyBirchDead02.NIF` | 0 | 2 | 1 | 100 % | NVGreyBirchDead02 falloutnv.esm:116B67 (vnv lod plugins.esp) |
| 195 | `landscape\trees\NVItalianCypressDead01.NIF` | 0 | 1 | 2 | 100 % | NVItalianCypressDead01 falloutnv.esm:116B6A (vnv lod plugins.esp) |
| 196 | `NVDLC02\landscape\trees\NVDLC02TreeZVG3.NIF` | 0 | 3 | 0 | 100 % | NVDLC02TreeG3 honesthearts.esm:00AACE (honesthearts.esm) |
| 197 | `NVDLC02\landscape\trees\NVDLC02TreeEVA1.NIF` | 0 | 3 | 0 | 100 % | NVDLC02TreeEVA1 honesthearts.esm:00F15F (honesthearts.esm) |
| 198 | `NVDLC02\landscape\trees\NVDLC02_RedCedEV02.NIF` | 0 | 3 | 0 | 100 % | NVDLC02RedCedEV02 honesthearts.esm:00F176 (honesthearts.esm) |
| 199 | `NVDLC02\landscape\trees\NVDLC02TreeEVG1.NIF` | 0 | 3 | 0 | 100 % | NVDLC02TreeEVG1 honesthearts.esm:00F2F7 (honesthearts.esm) |
| 200 | `landscape\TREES\vurt_bristlecone2.nif` | 0 | 0 | 3 | 100 % | vurtbristleconeB vurt's wfo.esm:01E0B2 (vurt's wfo.esm) |
| 201 | `landscape\trees\NVItalianCypressDead02.NIF` | 0 | 1 | 1 | 100 % | NVItalianCypressDead02 falloutnv.esm:116B6B (vnv lod plugins.esp) |
| 202 | `NVDLC02\landscape\trees\NVDLC02TreeZVG2.NIF` | 0 | 2 | 0 | 100 % | NVDLC02TreeG2 honesthearts.esm:00AACD (honesthearts.esm) |
| 203 | `NVDLC02\landscape\trees\NVDLC02TreeZVI2.NIF` | 0 | 2 | 0 | 100 % | NVDLC02TreeI2 honesthearts.esm:00AAD3 (honesthearts.esm) |
| 204 | `NVDLC02\landscape\trees\NVDLC02TreeTMA3.NIF` | 0 | 2 | 0 | 100 % | NVDLC02TreeTMA3 honesthearts.esm:00F155 (honesthearts.esm) |
| 205 | `NVDLC02\landscape\trees\NVDLC02TreeTMB1.NIF` | 0 | 2 | 0 | 100 % | NVDLC02TreeTMB1 honesthearts.esm:00F156 (honesthearts.esm) |
| 206 | `NVDLC02\landscape\trees\NVDLC02TreeTMF2.NIF` | 0 | 2 | 0 | 100 % | NVDLC02TreeTMF2 honesthearts.esm:00F15A (honesthearts.esm) |
| 207 | `NVDLC02\landscape\trees\NVDLC02TreeTMG2.NIF` | 0 | 2 | 0 | 100 % | NVDLC02TreeTMG2 honesthearts.esm:00F15D (honesthearts.esm) |
| 208 | `NVDLC02\landscape\trees\NVDLC02TreeTMG3.NIF` | 0 | 2 | 0 | 100 % | NVDLC02TreeTMG3 honesthearts.esm:00F15E (honesthearts.esm) |
| 209 | `NVDLC02\landscape\trees\NVDLC02TreeEVA2.NIF` | 0 | 2 | 0 | 100 % | NVDLC02TreeEVA2 honesthearts.esm:00F160 (honesthearts.esm) |
| 210 | `NVDLC02\landscape\trees\NVDLC02_RedCedEV03.NIF` | 0 | 2 | 0 | 100 % | NVDLC02RedCedEV03 honesthearts.esm:00F177 (honesthearts.esm) |
| 211 | `landscape\TREES\vurt_bristlecone7.nif` | 0 | 0 | 2 | 100 % | vurtbristleconeG vurt's wfo.esm:01A62D (vurt's wfo.esm) |
| 212 | `Landscape\trees\vurt_yucca.nif` | 0 | 0 | 2 | 100 % | vurtyucca flora overhaul.esp:00867E (flora overhaul.esp) |
| 213 | `landscape\trees\NVBananaYucca.NIF` | 0 | 1 | 0 | 100 % | NVBananaYucca falloutnv.esm:0EAC99 (vnv lod plugins.esp) |
| 214 | `landscape\trees\NVHoneyMesquite.NIF` | 0 | 1 | 0 | 100 % | NVHoneyMesquite falloutnv.esm:0EAC9F (vnv lod plugins.esp) |
| 215 | `NVDLC02\landscape\trees\NVDLC02TreeTMB2.NIF` | 0 | 1 | 0 | 100 % | NVDLC02TreeTMB2 honesthearts.esm:00F157 (honesthearts.esm) |
| 216 | `NVDLC02\landscape\trees\NVDLC02TreeTMF1.NIF` | 0 | 1 | 0 | 100 % | NVDLC02TreeTMF1 honesthearts.esm:00F159 (honesthearts.esm) |
| 217 | `NVDLC02\landscape\trees\NVDLC02TreeTMG1.NIF` | 0 | 1 | 0 | 100 % | NVDLC02TreeTMG1 honesthearts.esm:00F15C (honesthearts.esm) |
