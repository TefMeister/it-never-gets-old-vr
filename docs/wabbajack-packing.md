# Packing our TTW VR list into Wabbajack

Started 2026-12-08 (Tefa: *"make it so that it gets included in the wabbajack modlist and builds automatically for
anyone installing our modlist"*). The plan for turning `C:\Modlists\TTW VR` into a `.wabbajack` file. Kept current the
same session as every change to the list, like `ttw-vr-mod-trail.md`.

## What "builds automatically" means here

Wabbajack never runs a tool (xLODGen, the TTW installer, our Python builders) on the installer's PC. It does three
things only: downloads the listed archives, copies or patches files out of them, and writes out files carried inside
the `.wabbajack` file itself. So:

- **Downloaded mods** (Nexus, GitHub, mod.pub): Wabbajack fetches them; nothing of theirs travels in our file.
- **Files we generated or built** (the far view, our Bridge mods, merged or edited INIs): we make them ONCE on the
  Build PC, and Wabbajack carries the finished files inside the `.wabbajack` file ("inlined"). The person installing
  gets them already made, with no tool to run. That is the "automatic" part.
- **Consequence:** whenever a change to the list affects what the generated files were made from, we generate them
  again BEFORE compiling the next version (see "Regenerate when" below).

## How each part is carried

| Part | How Wabbajack gets it | Marker |
| --- | --- | --- |
| Nexus mods (most of section 2 of the trail, the 25 LOD resources) | download from Nexus (installer needs a Nexus login; Premium = automatic, free = a click per file) | none |
| GitHub release zips (kNVSE, ShowOff, JohnnyGuitar, xNVSE) | direct download link | none |
| TTW 3.4 | NOT built by Wabbajack. Same as Begin Again (its separator "PUT TALE OF TWO WASTELANDS MOD HERE", read from its .wabbajack 2026-12-08): the person runs the TTW installer into that mod folder after Wabbajack finishes. Our readme says how. | an empty `Tale of Two Wastelands` mod + separator |
| YUP TTW (mod.pub) | manual download (mod.pub has no Wabbajack downloader) or direct link if mod.pub allows | to check |
| TTWVR (KUPOkinz) | **from his own Nexus page, so he gets the download count** (Tefa's decision 2026-11-21, status board). Wabbajack cannot download from Discord; a web search on 2026-12-08 found no Nexus page for it yet. Until there is one, the only stopgap is a manual download (Wabbajack shows a link and waits for the file). ⚠️ Wabbajack checks the file's fingerprint, so each new TTWVR release means a new list version. Only Tefa talks to KUPOkinz (decision 2026-11-12). | none |
| NMC for TTW (4 archives built by the TTW installer) | **the person builds it, OPTIONAL** (Tefa's choice B, 2026-12-08): `INSTALL.md` Part 4. The list carries an empty `NMC Texture Pack for TTW` mod. ⚠️ Both far-view parts were generated WITH NMC's pictures (it replaces about 2,900 ground, 1,600 building and 1,300 interior textures), so without NMC the far land can look a shade off from the near land; a second far view made without NMC would fix that if it shows. | none |
| **NV Combat Animations, NV Workshop pieces** (made by their setup programs from the person's own Fallout 4; FO-118, FO-119) | **the person builds them, OPTIONAL**, like NMC: they hold Fallout 4's animations and models, so nobody may be handed ours. NV Combat and NV Workshop themselves are direct GitHub downloads. Until both are proven they are switched off and not in the list at all. | **NONE, never mark them** |
| Our Bridge mods (sky, water fade, Stewie fix, TTWVR settings, main menu picture) | inlined | `WABBAJACK_NOMATCH_INCLUDE` |
| **`TTW VR LOD - Terrain`, `TTW VR LOD - Objects`** (xLODGen output) | **separate download archives (DECIDED 2026-12-08, Tefa: "B yes, otherwise every little change to the modlist it has to be downloaded right?")**: each packed as its own archive, hosted on Nexus (Tefa 2026-12-08: "nexus it will be"), so a list update does not make anyone download the far view again unless it was rebuilt. Until the hosting exists they stay marked for inlining. | `WABBAJACK_NOMATCH_INCLUDE` for now |
| Profile INIs, `ModOrganizer.ini`, load order | Wabbajack carries profile files by itself | none |

The marker: the word `WABBAJACK_NOMATCH_INCLUDE` in the mod's notes in Mod Organizer (it lands in the mod's
`meta.ini`), or, in the newer Wabbajack app, the mod folder added to the compiler's "Nomatch Include" list. It means
"any file in here that comes from no download: carry it inside the list". Wabbajack wiki, modlist author pages
(Pre-Compilation, Compilation Settings). Never `WABBAJACK_INCLUDE` on a downloaded mod: that would hand out other
people's files.

**Where the list file goes:** Tefa's call. The board's decision of 2026-11-21 talks about publishing the list on
Wabbajack; the standing rule says no public releases without Tefa's word. Until Tefa says otherwise, it stays a
file for named people.

**Size, measured 2026-12-08:** the generated far view is 6.3 GB on disk (terrain 3.0 GB, objects 3.3 GB) before
packing. Inlined, the `.wabbajack` file grows by most of that. The other way, the one Begin Again uses (its far view is
two Nexus downloads, 0.9 + 3.1 GB): pack each far-view mod as an archive, host it where Wabbajack can download it (MEGA
works with Wabbajack), and the list file stays small. **DECIDED 2026-12-08: B** (separate downloads; Tefa, after leaning to A: *"B yes, otherwise every little change to the modlist it has to be downloaded right?"*).

## The install guide

`INSTALL.md` (repo top): the step-by-step for anyone, kept in step with the list after EVERY change, even when nothing in
it changes (Tefa 2026-12-08): `python tools/install_guide_check.py`, read it through, fix, `--stamp`.

## Regenerate when

Generate the far view again (both xLODGen runs, `docs/ttw-vr-mod-trail.md` section 6b) before compiling a new list
version if any of these changed: a flora or tree mod, any mod under the `LOD` separator, NMC or another landscape
texture pack, any plugin that edits the world (`.esm`/`.esp` placing objects or land), Wasted Return of LOD. Settings,
weapons, armour, scripts and our shader mods do NOT need it.

## Still to do before the first compile

1. TTWVR on Nexus (above; Tefa's side). SpringHeelJon's permission only if any Begin Again file is used (none so far).
2. NMC: decided (B, optional). Far view with or without NMC: decide after a look with NMC unticked.
2b. Far view: B, decided 2026-12-08. Hosted on Nexus (Tefa 2026-12-08: "nexus it will be"). TTWVR: keep building on the Build PC until it is on Nexus (Tefa 2026-12-08).
3. Install Wabbajack (through Lanes' quiet installer), point its compiler at `C:\Modlists\TTW VR`, profile `TTW VR`,
   downloads folder = the install kit; first compile; read its report for every file it could not match.
4. Test the result on the Workshop PC (a stranger's PC): the job goes through `workshop.py send`.

## Change log

- 2026-12-08: plan written; Begin Again 6.1.0's list file read (TTW is not built by Wabbajack there: its separator
  "PUT TALE OF TWO WASTELANDS MOD HERE"; its far view = two Nexus downloads). Our 7 own mods marked
  `WABBAJACK_NOMATCH_INCLUDE` (`tools/wabbajack_mark_ours.py`; Wabbajack wiki, Pre-Compilation and Compilation Settings).
