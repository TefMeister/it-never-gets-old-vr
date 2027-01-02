# How to install It Never Gets Old VR: step by step, for anyone

Fallout 3 and Fallout: New Vegas together (Tale of Two Wastelands), played in VR with KUPOkinz's VR mod (Tale of Two
Realities), with our own picks on top. This page is written so you can do it alone, without help, and without knowing
anything about computers or mods. Do the steps in order. Do not skip one.

> **How to read this page:** every step says what to do, then what you should see. If you do not see that, stop and look
> at "If something goes wrong" at the bottom.
>
> Lines marked **⏳ NOT READY YET** are parts that do not exist yet (the list is still being built). Lines marked
> **❓ NOT TRIED YET** were written from what we know but have not been done by someone following this page.

**Guide checked against the list:** 2027-01-02.

---

## What you need before you start

- A Windows PC with a good graphics card (made on an RTX 5080).
- A Meta Quest 3 (or Quest 2), and **Virtual Desktop** bought from the Meta store (the app in the headset) with its
  **Streamer** app installed on the PC (free, from vrdesktop.net).
- **Fallout 3: Game of the Year Edition** and **Fallout: New Vegas** on Steam. You need both.
- A free account on **nexusmods.com** (where most mods come from). With Nexus Premium the downloads go by themselves;
  without it you click "Slow download" once for each mod (there are many).
- **At least 80 GB of free space** on your C: drive (the games about 18 GB, the finished list about 32 GB, the
  downloads on top). Measured on our PC, 2026-12-08.
- About half a day. Most of it is waiting.

---

## Part 1: The two games

1. Open **Steam**. Install **Fallout 3: Game of the Year Edition** and **Fallout: New Vegas**.
2. Start **Fallout 3** once from Steam. When you see the main menu (New / Load / Settings / Quit), click **Quit**.
3. Start **Fallout: New Vegas** once from Steam. When a small window asks about settings, click **Play**. When you
   see the main menu, click **Quit**.

   *Why:* starting each game once lets it make its own setting files. The next steps need them.

---

## Part 2: The list itself (Wabbajack)

Wabbajack is a free program that downloads every mod and puts them together for you, exactly like ours.

4. ⏳ **NOT READY YET: the list file (`It Never Gets Old VR.wabbajack`) does not exist yet.** When it does, this step says
   where to get it.
5. Go to **wabbajack.org** and download Wabbajack. Make a new folder **`C:\Wabbajack`** and put the downloaded file
   in it. (Not on the Desktop and not in "Program Files": Wabbajack does not work well there.)
6. Double-click **Wabbajack.exe**. Let it update itself if it asks.
7. ❓ NOT TRIED YET. In Wabbajack: **Install from disk**, pick the `It Never Gets Old VR.wabbajack` file.
   - **Installation location:** `C:\Modlists\TTW VR`
   - **Download location:** `C:\Modlists\TTW VR\downloads`
8. Click the big **Start** button. Wabbajack asks you to log in to Nexus the first time: do it.
9. **The VR mod (TTWVR) is a hand download.** ⏳ NOT READY YET: it is only shared on the TTWVR Discord now. When it is on
   KUPOkinz's Nexus page, Wabbajack downloads it by itself and this step goes away.
10. Wait until Wabbajack says it is finished. This takes a long time (hours on a slow connection). You can leave the PC.

    You should see: a finished message, and a folder `C:\Modlists\TTW VR` with `ModOrganizer.exe` in it.

10a. ❓ NOT TRIED YET. **Two things go into the game's own folder** (Wabbajack does not touch the game folder). Open
     `C:\Modlists\TTW VR\Game Folder Files`, select everything in it, copy, and paste it into
     `C:\Steam\steamapps\common\Fallout New Vegas` (or wherever your Steam keeps New Vegas: in Steam, right-click
     Fallout: New Vegas > **Manage > Browse local files**). Say **Yes to replace**.
10b. In that same game folder, double-click **`FNVpatch.exe`** once. A black window flashes and closes.

     *Why:* the first is the script extender most mods need; the second lets the game use more memory. You should see
     a new file **`FalloutNV_backup.exe`** in the game folder: that means the patch worked.

---

## Part 3: Tale of Two Wastelands (you build this yourself; Wabbajack is not allowed to)

11. Go to **ttw.gg** and follow its download link for **Tale of Two Wastelands 3.4** (it leads to mod.pub; you need
    a free account there). You get one big `.7z` file.
12. Make a folder **`C:\TTW install`**. Unpack the `.7z` file into it (right-click the file > **Extract all**, or use
    7-Zip if Windows cannot open it). You should see `TTW Install.exe` in that folder.
13. Double-click **`TTW Install.exe`**. It finds Fallout 3 and New Vegas by itself; check both paths point at your
    Steam games.
14. For the **output** (where TTW is built), pick exactly:
    **`C:\Modlists\TTW VR\mods\Tale of Two Wastelands`**
15. Click **Install**. Wait. It is done when it says so. It builds about 18 GB.

    You should see: the folder `C:\Modlists\TTW VR\mods\Tale of Two Wastelands` is full of files.

---

## Part 4: Better textures (NMC), OPTIONAL

NMC's texture packs make walls, rocks and the ground sharper. **You can skip this whole part**: the game works without
it. ⚠️ One thing to know: the far view (the hills and towns in the distance) in our list was made with NMC's
pictures, so without NMC the far land may look a shade different from the land close to you.

16. Download these 5 files from Nexus (on each page: the **Files** tab, then the file with this name, **Manual download**):
    - Fallout 3 Nexus, mod 12056: **NMCs Texture Pack LARGE Pack SINGLE FILE FOR NMM**
    - New Vegas Nexus, mod 43135: **NMCs Textures NV MEDIUM Pack Part 1 of 2 FOR NMM**
    - New Vegas Nexus, mod 43135: **NMCs Textures NV MEDIUM Pack Part 2 of 2 FOR NMM**
    - New Vegas Nexus, mod 43135: **NMC New Vegas Patch for ALL Sized packs**
    - New Vegas Nexus, mod 67918: **TTW NMC Intaller Package** (spelled like that on the page)
17. Make two folders: **`C:\NMC\Fallout 3`** and **`C:\NMC\New Vegas`**.
18. Unpack the **Fallout 3** pack into `C:\NMC\Fallout 3`.
19. Unpack **Part 1**, then **Part 2**, then the **Patch**, all three into `C:\NMC\New Vegas` (in that order; say
    **Yes to replace** when Windows asks).
20. Unpack the **TTW NMC Installer Package**. Copy the file **`TTW NMC.mpi`** from it into `C:\TTW install` (next to
    `TTW Install.exe`).
21. ❓ NOT TRIED YET (exact screens). Start **`TTW Install.exe`** again and choose the **TTW NMC** package. It asks for
    three folders:
    - Fallout 3 NMC: `C:\NMC\Fallout 3`
    - New Vegas NMC: `C:\NMC\New Vegas`
    - Output: **`C:\Modlists\TTW VR\mods\NMC Texture Pack for TTW`**
22. Click **Install** and wait.

    You should see: 4 files named `TaleOfTwoWastelands - zNMC01.bsa` to `zNMC04.bsa` (about 4.5 GB together) in that
    output folder.
23. When the game works, you can delete `C:\NMC` (about 10 GB).

---

## Part 5: The headset

24. On the PC, open the **Virtual Desktop Streamer**. In the headset, open **Virtual Desktop** and connect to your PC.
25. In Virtual Desktop (in the headset): **Settings > Streaming**, turn **Forward Tracking Data** ON.

---

## Part 6: Start the game

26. In `C:\Modlists\TTW VR`, double-click **`ModOrganizer.exe`**. (Tip: right-click it > **Send to > Desktop** to make
    a shortcut.)
27. At the top of Mod Organizer, **Profile** must say **TTW VR**.
28. Top right: the drop-down must say **Tale of Two Wastelands**. Click **Run**.
29. Put the headset on, **stand up straight**. The game starts in VR.
30. In the game: hold **both arms straight out in front of you** and **hold both triggers** until the controllers
    buzz. That tells the game how tall you are.
31. Start a new game, or load one.

How to play (buttons, menus, holsters): `docs/ttwvr-controls.md` in this project.

**The clock runs slower on purpose.** One day in the game lasts 96 real minutes instead of 48, and dawn and dusk take a little
longer than the rest (our mod **It Never Gets Old - Slower Days**, already ticked). Hunger, sleep and shop hours slow down with
it. If you want the old clock back, untick that mod in Mod Organizer's left list before you start the game.

**Some trees move a little, on purpose.** The thin branches of the trees, in the Capital Wasteland and in the Mojave, drift by up to
about 4 cm, those of dead trees about 2 cm; only the twenty or so nearest ones move at a time (our mod
**It Never Gets Old - Swaying Trees**, already ticked). If you would rather have them still, or a forest runs slowly, untick that mod in
Mod Organizer's left list before you start the game. Nothing else changes, and your saves do not depend on it.

**If your processor has two kinds of cores** (Intel, 12th generation and later), our mod **It Never Gets Old - Fast Cores** (already ticked)
keeps the game on the fast ones; the VR mod puts it on a slow one, which costs about a tenth of the speed in the heaviest places. On
every other processor it does nothing. To be rid of it, untick it in Mod Organizer's left list.

**It Never Gets Old - Fresh People List** (already ticked) is a small repair of ours for this version of the VR mod: without it the game can
crash at the moment you arrive somewhere else after leaving a place with people near you. With any other version of the VR mod it does nothing.

**If you use OFXR-Bridge** (a separate program that fills in pictures between the ones a game draws), our mod **It Never Gets Old - No Frame Bridge**
(already ticked) keeps it out of this game, so the game draws every picture itself. Your other games keep the bridge. Without that program the
mod does nothing. If your PC cannot hold the full speed and you want the bridge here too, untick the mod in Mod Organizer's left list.

**The grass moves less than you may remember.** It leans in the wind a quarter as far as in the game as it ships. If you want the old
grass back, open the profile's `falloutcustom.ini` (in Mod Organizer: the puzzle icon, then INI Editor) and delete the two lines that
begin with `fGrassWindMagnitude`.

**There are mountains at the edge of the Mojave.** Three mods add mountains round the edge of the map, a proper Mount Charleston and more
of the Vegas skyline, all in the distance. In Mod Organizer's left list they belong together: **Mojave Mountain Ranges**, **Mojave
Mountains**, **Mojave Skylines - Exteriors**, **It Never Gets Old - Mojave Mountains Patch** and **TTW VR LOD - Objects - Mojave
Mountains**, all already ticked. If you want the old horizon back, untick all five, not just some of them.

**Two mods of ours you leave switched off for now.** In Mod Organizer's left list you may see **It Never Gets Old -
Core Rules** and **It Never Gets Old - EVP link** with no tick. That is right: do not tick them.
- *Core Rules* is our own change to how a character grows (every stat and skill starts at 0, one stat point per
  level, no tag skills, a skill can only go as high as ten times its stat, the same number of skill books for
  every skill, eight traits that do something else), to how armor works (it takes the damage before your health does;
  chems and drinks that protect make every hit smaller), to how tough creatures and robots are (robots need energy
  weapons), and everyone leaves Vault 101 with the same small starter kit; the free bonus packs are gone. It is still being built and tested; it is not ready to play with. When it is, its plugin `It Never Gets Old - Core Rules.esp` must be the LAST one in the
  right-hand list.
- *EVP link* only matters to people who use our separate helper program, Enhanced VR Presence. The game plays the
  same without it.

The two mods of ours above are made from the files in this project's `core-rules` and `evp` folders (each has a `build.bat`); you never
have to build anything yourself.

**Fallout 4's combat and settlement building: ⏳ NOT READY YET.** On our own PC two more mods wait in the list with no tick, **NV
Combat** and **NV Workshop**. They have not been started in this game yet, so they are not part of the list you install, and there is
nothing for you to do. When they are ready, a step will be added here: they need your own copy of Fallout 4 on Steam for about an hour,
because your PC makes the parts out of it. Without Fallout 4 the list simply plays without them.

---

## If something goes wrong

| What you see | What to do |
| --- | --- |
| A box at start about **Stewie's Tweaks** or **NVTF** settings | The list was not fully installed: run Wabbajack again (step 7), it fixes what is missing. |
| The game closes by itself | In `C:\Steam\steamapps\common\Fallout New Vegas` open **`CrashLogger.log`**. Post it (with what you did) as an issue on our GitHub page. |
| The game starts flat on the monitor, not in the headset | Virtual Desktop was not connected before step 28. Quit the game, connect, try again. |
| The game hangs when you Quit | Wait 20 seconds; if still stuck, close it from the Task Manager. |
| You are too tall or too short in the game | Redo step 30, standing straight. |

---

*List fingerprint (for us, to know when this page must be checked again):* `78c7550fa411878c`
