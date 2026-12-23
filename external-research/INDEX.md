# Research index

**Last `/gr` pass: 2026-12-23 — CHECK-IN.** Inbox empty. **FO-047 (field repair kit): the public New Vegas source project answers "how does the repair screen pick donors and work out the result"**, with the four places to change (pointer in `engine-research/inbox/`). Also a second New Vegas VR mod with a TTW installer (MCassador), a test bridge for FNVVR (joschi127), and FNVVR Reborn v1.2.3.

_Previous: **Last `/gr` pass: 2026-12-12 — CHECK-IN.** For the tree job (FO-024): New Vegas tree-sway mods by Ashens2014 bake a looping animation into the tree model (no plugin; collision and dense-grove frame costs noted), the SpeedTree trees probably move only their leaves, and the decomp holds the game's wind speed and direction (pointer in `engine-research/inbox/`); FNVVR Reborn reached v1.2.2. Floating papers (FO-023): no public fix found for flat litter over bending ground. fnv-mcp unchanged since 0.5.2b (11-30); fnv_decomp only added clang build fixes (12-02 to 12-10); no TTWVR news found online._

_Previous: **Last `/gr` pass: 2026-11-25 — CHECK-IN.** Inbox empty. FNVVR Reborn reached v1.0.0 (11-24) with an OpenXR backend and named TTW lists in v0.21's scope fix; its known-issue list doubles as a checklist for Begin Again. TTWVR (KeenGamer 11-18) already known._

_Previous: **Last `/gr` pass: 2026-11-21 — CHECK-IN.** FNVVR Reborn v0.18-v0.20 points lasers at a game menu (the companion wheel), fixed distant water again and found the water timer and several fades running once per eye (double-speed water, different in each eye); KeenGamer reports TTWVR publicly released on 2026-11-17 (no version named); one topic._

_Previous: **Last `/gr` pass: 2026-11-14 — FULL.** Folder set up this pass (index, credits, topics, inbox); found FNVVR Reborn, a second New Vegas VR mod whose public notes already met our sky/far-view, water and Stewie's Tweaks faults (the sky dome must be centred on each eye), and the Stewie's Tweaks INI switch behind the grabbed-weight crash hook; two pointers in `engine-research/inbox/`._

Status tags: 🆕 new · 👀 being looked at · ✅ used / confirmed · ❌ dead end.

| Date | Topic | Status | Summary |
| --- | --- | --- | --- |
| 2026-12-23 | [How New Vegas' repair screen picks donors and works out the result (for the field repair kit)](topics/2026-12-23-how-the-repair-screen-picks-donors-and-works-out-the-result.md) | 🆕 | Answers FO-047's first step by reading: one function chooses the donors, one formula gives the result, one click handler uses the donor up; four places to change, and the power armor exception (FO-049) fits in the first. |
| 2026-12-23 | [A second New Vegas VR mod with a TTW installer (MCassador), a test bridge (joschi127), FNVVR Reborn v1.2.3](topics/2026-12-23-a-second-new-vegas-vr-mod-with-a-ttw-installer-and-a-test-bridge.md) | 🆕 | Watch and compare: full body, holsters, hand reloads and a wrist Pip-Boy on TTW; a plugin that lets test scripts wait for game frames; a flick gesture that opened by itself at low frame rates. |
| 2026-12-12 | [How others made New Vegas trees sway, and what the game itself knows about wind](topics/2026-12-12-how-others-made-fnv-trees-sway.md) | 🆕 | For FO-024: the New Vegas mods bake a looping branch animation into each model (same one-node-per-branch cut as route 3, no plugin); keep the original collision; dense groves cost frames (Jacobstown red cedars); SpeedTree trees probably flutter leaves only; `Sky` wind speed and angle are the weather input. |
| 2026-12-12 | [FNVVR Reborn v1.1.0 to v1.2.2: a touchable Pip-Boy, magazine and slide on A, a decals-off performance mode](topics/2026-12-12-fnvvr-reborn-v110-to-v122.md) | 🆕 | Ideas for the board (eating by hand, Pip-Boy by touch, magazine drop, a revolver flick that ignores arm swings); a one-eye particle fault blamed on Vanilla Plus Particles' soft-particle shader, worth checking under TTWVR. |
| 2026-11-25 | [FNVVR Reborn v0.21 and v1.0.0: an OpenXR route, and TTW lists named](topics/2026-11-25-fnvvr-reborn-v021-v100-openxr-and-ttw.md) | 🆕 | v1.0.0 plays on OpenXR without SteamVR (Touch only), drops v0.21's performance mode, fixes TTW-list scope reticles; its known issues (UI Organizer HUD, JohnnyGuitar overlays, NVAC, three lStewieAl settings) are worth checking in Begin Again. |
| 2026-11-21 | [FNVVR Reborn v0.18.0 to v0.20.0: lasers in a game menu, distant water, effects run once per eye; TTWVR's public release reported](topics/2026-11-21-fnvvr-reborn-v018-to-v020-lasers-water-once-per-frame.md) | 🆕 | The shape for pointing at menus (FO-017), a check for double-speed or per-eye water (FO-002, FO-004), and a nudge to look for a TTWVR build newer than 1.0.0 |
| 2026-11-14 | [FNVVR Reborn: a second New Vegas VR mod whose release notes already name our far-view, water and Stewie's Tweaks faults](topics/2026-11-14-fnvvr-reborn-already-met-our-sky-water-and-stewie-faults.md) | 🆕 | df4l's DXVK-based mod centred the sky dome on each eye (clouds stopped moving against the head), fixed distant water going grey and flat at the sides, gave each eye its own water reflection, and lists three Stewie's Tweaks settings to keep off in VR; a sideways-only head test separates a one-centre far pass from other causes of the swim. |
| 2026-11-14 | [The Stewie's Tweaks crash hook and the INI switch behind it](topics/2026-11-14-stewie-tweaks-grabbed-weight-switch.md) | 🆕 | `IsOverencumberedAddGrabbedWeightHook` matches `bEncumbranceIncludesGrabbedItems` ("include grabbed item weight"); check Begin Again's value, a VR-only 0 in our own MO2 mod would take the hook out. No public crash report, no public source. |
| 2026-11-12 | [TTWVR 1.0.0: setup and controls, from the author's pinned Discord messages](ttwvr/2026-11-12-ttwvr-1.0.0-controls-and-setup-from-the-discord-pins.md) | ✅ | Passed on by Tefa; install order, calibration, every control; the ReShade OpenXR layer fix does not apply here. Kept in `ttwvr/` where it was first filed. |

## How to add a topic

1. New file in `topics/`, named `YYYY-MM-DD-short-slug.md`.
2. One row added to the table above, newest at the top.
3. Status tags change only here, by the research session; the modding side sends its verdicts through [`inbox/`](inbox/).

Where the outside facts on TTWVR, Begin Again and TTW come from: [README.md](README.md). Every source: [CREDITS.md](CREDITS.md).
