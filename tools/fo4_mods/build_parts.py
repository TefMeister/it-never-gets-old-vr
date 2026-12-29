"""Runs NV Combat's Animation Builder and NV Workshop's setup side by side, at low priority, and watches the memory.

    python build_parts.py [combat] [workshop]      (nothing named = both)

Both read Fallout 4's Data. The game's side: the workshop reads a linked folder (game_view.py mixed), the combat builder one
archive made for it (people_archive.py, from game_view.py make). Both write into the work folder only; install.py `built` moves the finished parts into Mod Organizer. Logs: WORK/combat.log, WORK/workshop.log.
"""
import ctypes
import os
import subprocess
import sys
import time
from pathlib import Path

WORK = Path("C:/Modlists/_fo4-mods-work")
F4 = Path("C:/Steam/steamapps/common/Fallout 4/Data")
NV = WORK / "game-pieces"                    # game_view.py mixed
PEOPLE = WORK / "game-people/Data"          # people_archive.py: the builder reads one archive, TTW keeps them in several
JOBS_COMBAT, JOBS_WORKSHOP = "12", "6"      # 20 threads here; two are left for the person
LOW_GB = 4.0                                # say so when free memory falls under this
LOOK_S = 15
QUIET = subprocess.BELOW_NORMAL_PRIORITY_CLASS | subprocess.CREATE_NO_WINDOW


def free_gb():
    class Mem(ctypes.Structure):
        _fields_ = [("n", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [(k, ctypes.c_ulonglong) for k in
                    ("total", "free", "pt", "pf", "vt", "vf", "ve")]
    m = Mem()
    m.n = ctypes.sizeof(m)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.free / 2 ** 30


def commands():
    b = WORK / "builder/NV Combat Animation Builder/NVCombatAnimBuilder.exe"
    s = WORK / "setup/NV Workshop/NVWorkshopSetup.exe"
    return {
        "combat": [b, "--f4-data", F4, "--nv-data", PEOPLE, "--out", WORK / "out/NV Combat Animations"],
        "workshop": [s, "--f4-data", F4, "--nv-data", NV / "Data", "--plugins", NV / "plugins.txt",
                     "--out", WORK / "out/NV Workshop pieces", "--work", WORK / "workshop-work", "--jobs", JOBS_WORKSHOP],
    }


def main(which):
    for need in (F4 / "Fallout4.esm", F4 / "Fallout4 - Animations.ba2", NV / "Data/FalloutNV.esm", PEOPLE / "Fallout - Meshes.bsa"):
        if not need.exists():
            sys.exit("missing: %s" % need)
    env = dict(os.environ, NVC_JOBS=JOBS_COMBAT)
    began, running, low = time.time(), {}, free_gb()
    for name in which:
        log = open(WORK / (name + ".log"), "w", encoding="utf-8")
        running[name] = subprocess.Popen([str(c) for c in commands()[name]], stdin=subprocess.DEVNULL, stdout=log,
                                         stderr=subprocess.STDOUT, env=env, creationflags=QUIET)
    bad = 0
    while running:
        time.sleep(LOOK_S)
        now = free_gb()
        if now < LOW_GB <= low:
            print("free memory down to %.1f GB" % now, flush=True)
        low = min(low, now)
        for name, p in list(running.items()):
            if p.poll() is not None:
                print("%s ended with %d after %.0f minutes" % (name, p.returncode, (time.time() - began) / 60), flush=True)
                bad |= p.returncode != 0
                del running[name]
    print("lowest free memory %.1f GB" % low)
    return bad


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or ["combat", "workshop"]))
