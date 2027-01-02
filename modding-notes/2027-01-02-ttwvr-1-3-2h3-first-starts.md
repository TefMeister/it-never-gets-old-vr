# 2027-01-02: TTWVR 1.3.2 hotfix 3, its first starts on the pretend headset   [FO-117, 121, 122, 123, 024, 097, 114, 116]

/lm by Tefa's yes, Opus, this PC (RTX 5080, i5-14600K, 90 Hz). Test profile, simulated headset, nothing saved. What was new since the last run: the VR mod
(1.3.2h3 instead of 1.3h4), the trees of 2026-12-28, the calmer grass, the Mojave horizon; later the same day NV Destruction 2.1.0.
Logs and dumps of the starts named here are kept in the install kit (`2027-01-02\logs`).

## 1. It starts and plays

- First start 57 s to the loaded save, 318 of the VR mod's shaders ready, no crash, closed by its own quit. `[verified-live 2027-01-02, n=1]`; later starts the same way (section 4).
- The red line `[move] Actor::Move ... is not the code read out of the exe` is old and known (FO-037, kNVSE); 1.3h4 wrote it too.
- Five 64-bit OpenXR layers are "switched off for this game": right, the game is 32-bit.
- Its multiplayer: "ready" in the log, no port open, no firewall rule. 1.3h4 had the same line.
- **Trees, dead trees, grass** (Point Lookout, RobberCamp; eight pictures from a still camera, mean difference in grey levels): a near tree 7.5, bare trees 1.7, grass 3.0, a tin
  plate 0.2. They move, the ground does not. Whether it looks right is Tefa's (FO-024, 097, 114).
- **The Mojave horizon** (FO-116): from the ground at the Goodsprings cemetery the mountains close the edge all round, eight views, no gap. From 120 m up in the air the same
  mountains show gaps and floating pieces; nobody stands there.

## 2. The slow spot was the processor: FO-121

1.3.2h3 gives the game's own thread one processor core for itself. On this processor it takes number 18, one of the eight slow ones
(log: `[cores] 14 cores, the game's own thread on core 18 (1 halves)`). There is no setting for it. Same place, switched live `[measured]`:

| The game's own thread | pictures a second, RobberCamp |
|---|---|
| on core 18 (as the VR mod leaves it) | 82.3, 81.1 |
| on one fast core | 90.7, 90.7 |
| free to go anywhere | 90.8 |
| on all fast cores | 90.6 |
| for comparison 1.3h4, 2026-12-27 | 86.0 |

90 is the headset's limit. My first guess, that the dead trees cost it, was wrong: 66.1 and 70.6 with them moving, 72.7 and 66.8 standing still.
**Our add-on `fast-cores/`** looks every 300 pictures and, when the game's own thread has been tied to a slow core, allows it all the fast ones. After a fresh start with it: 90.7.

## 3. The crash on a trip: F-840, FO-123 (fixed by ours)

`TTWVR.dll+0x34C0D7`, main thread, reading something that is gone: twice, both on the trip RobberCamp (Point Lookout) to Goodsprings, on the first picture after it.
Read out of the file `[inferred-static]`: the function at +0x34B860 keeps a list of up to 24 people near the player (list +0x2155B98, length +0x2155E98),
makes it again only when its picture counter (+0x2155E9C) is a multiple of six, and goes through it in EVERY picture. After a trip the people are gone and the list still has them, for
up to five pictures. 1.3.1h2 and 1.3h4 do not have this code.
**Our add-on `fresh-people-list/`** sets that counter to 0 at the start of every picture, so the list is always made before it is used. No code is changed; it recognises
the place by 47 bytes that must stand there exactly once (found in 1.3.2h3, not in the two older ones: `find_test`), else it does nothing and says so.
That it takes hold, read from outside while the game jumped (`test/watch_counter.py`): the counter is only ever 0 or 1, and the list is empty as soon as the player is in Goodsprings.

## 4. The test starts

`tools/jump_test.py` (FO-122) starts the test profile with chosen mods ticked and jumps to and fro by loading screen.

The trip that crashed, RobberCamp to Goodsprings, counted over all starts of the day `[verified-live 2027-01-02]`:

| What was ticked | starts | trips | what happened |
|---|---|---|---|
| 1.3.2h3 without our repair | 8 | 34 | **4 crashes, all at +0x34C0D7; 1 freeze** |
| 1.3.2h3 with our repair | 5 | 41 | **nothing** (by luck alone: less than 1 in 100) |
| 1.3h4, the old one | 3 | 14 | 1 crash, in the game's own loading queue (`FalloutNV.exe+0x4DD9D`, a loading task already thrown away) |

- It does not matter whether NV Destruction is 1.0.0 or 2.1.0 or Fast Cores is ticked: too few trips to compare those, and the cause is read in the VR mod itself.
- **Closing:** 1.3.2h3 closed by its own quit without a crash record in every start that got that far (10 of 10); 1.3h4 crashed while closing in 3 of 3 (F-514, fixed by the new version).
- **The older two-cell crash (F-719) stays open:** eight jumps of two cells east on 1.3.2h3, no crash, but the old version did not crash on them either, so this says nothing.

- My own slip: the test first called a FROZEN game "20 jumps, no crash" (it only looked for a crash line). It now asks the game after every jump and looks for the VR mod's freeze record.
- **The freeze, F-841, once:** 12:58, in the loading screen of the same trip, about the sixth in that start, with Fast Cores unticked. The main thread goes round in Stewie Tweaks'
  walk through the loaded models (`nvse_stewie_tweaks.dll+0x3B5D0`), called from the game's model loader. The eight older freeze records on this PC (2026-12-22 and 27) stopped in other places.
  The old VR mod's crash above was in the same queue of the game, so the new VR mod is probably not to blame. Once each in 88 trips, never known from play.

## 5. Everything in, the last start

- RobberCamp, combat off: **90.5** pictures a second (the limit is 90), over 10 s. `[measured]`
- **NV Destruction 2.1.0 breaks things in VR:** a missile blast beside the truck wreck in Goodsprings (00120E8C): 38 panels, 9 cut apart, 10 blown off, nothing left standing but the frame.
  The worst picture took 15.3 ms, 4.7 of them its own. Pictures before and after are in the install kit. `[verified-live 2027-01-02, n=1]`
- Not looked at: V.A.T.S. with its new view setting, hands, menus: that is for the headset.

## 6. OFXR-Bridge joins Fallout too, and halves what the game draws (afternoon, pretend headset)

- With the bridge's tray program on (it is on for Silent Hill 2), its 32-bit part (`XR_APILAYER_XRFrameBridge_x86.dll`) loads into Fallout as well: RobberCamp **45 pictures a second drawn, 90 shown**
  (its own status: app 45.2, out 90.4, 45.7 ms delay); the game's main thread spends half its time waiting in it. `[measured, n=1]`
- Started with `XRFG_DISABLE_OFXR_BRIDGE_X86=1` in the environment: **90.0** at the same spot, card about half busy. `[measured, n=1 start, 3 stretches of 5 s]` TTWVR itself only switches off the
  bridge's 64-bit entry, not this one.
- So: **every desk measurement of speed sets that variable**, or says that the bridge was on. This morning's 90.5 was before the tray program started.
- The layers that got in on the desk: VR Bench, the bridge, the VR recorder (Tefa's, installed 2027-01-02, `DISABLE_VRVISION_LAYER=1` keeps it out). Recorder on: 90.0, 90.0, 90.0 closed against 89.6,
  90.0, 88.6 recording; the card 49.2 against 52.9 %. `[measured, n=3 pairs]`
- `Upscaler=Off` on the desk puts the picture in the top left corner only (2944x2208 in a 4096x3456 frame): keep DLSS on for desk runs. `Ray Tracing=On` works on the desk: 65 pictures a second at RobberCamp. `[measured, n=1]`
- Four starts, four clean closes, no crash file.
- **Our add-on `no-frame-bridge/` (FO-126) does it for good**, in Fallout only: it sets that same switch when the script extender loads it, before the VR mod opens the headset. With the bridge's tray program on and no switch in the
  environment: 90.0, 89.6, 90.0 at RobberCamp, no bridge part in the game, the bridge's own status: no game. Tefa's own profile, main menu: the same. `[verified-live 2027-01-02, n=2 starts; the speed n=1 start]`
