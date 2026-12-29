"""One folder that looks like the game's Data folder as our list has it, for setup programs that read the game's files.

NV Combat's Animation Builder and NV Workshop's setup look for New Vegas in Steam's folder and would build from the plain
game; in our list Tale of Two Wastelands replaces FalloutNV.esm and the big archives. This makes a folder of hard links (no
copies, no space) to the top-level files the profile really loads: Steam's Data, then every ticked mod, lowest first.
The setup programs only read it. Deleting the folder afterwards leaves the real files alone.

"mixed" is for NV Workshop's setup: it knows only the plain game's archive names, and Two Wastelands moved some models it
measures (the wood shacks with their boards) into archives of its own ("boards.dds: no vanilla shape found to measure").

    python game_view.py make  <folder> [--profile "TTW VR"]
    python game_view.py mixed <folder> [--profile "TTW VR"]      the plugins as our list has them, the archives as Steam ships them
    python game_view.py check <folder>      are the real files still as they were?
    python game_view.py drop  <folder>
"""
import json
import os
import shutil
import sys
from pathlib import Path

MO = Path("C:/Modlists/TTW VR")
GAME = Path("C:/Steam/steamapps/common/Fallout New Vegas/Data")
KINDS = {".esm", ".esp", ".bsa", ".nam", ".override"}
NOTE = "game_view.json"          # what was linked, with size and date


def layers(profile):
    lines = (MO / "profiles" / profile / "modlist.txt").read_text(encoding="utf-8").splitlines()
    on = [ln[1:].strip() for ln in lines if ln.startswith("+")]
    return [GAME] + [MO / "mods" / m for m in reversed(on)]      # the list's first line wins, so it comes last here


def make(folder, profile, mixed=False):
    if folder.exists():
        sys.exit("%s is there already: drop it first" % folder)
    win = {}
    for layer in layers(profile):
        for f in layer.iterdir() if layer.is_dir() else ():
            if f.is_file() and f.suffix.lower() in KINDS:
                win[f.name.lower()] = f
    if mixed:
        win = {n: f for n, f in win.items() if f.suffix.lower() != ".bsa" and f.suffix.lower() != ".override"}
        win.update({f.name.lower(): f for f in GAME.iterdir() if f.suffix.lower() == ".bsa"})
    data = folder / "Data"
    data.mkdir(parents=True)
    note = {}
    for f in win.values():
        os.link(f, data / f.name)
        st = f.stat()
        note[str(f)] = [st.st_size, st.st_mtime_ns]
    shutil.copy2(MO / "profiles" / profile / "plugins.txt", folder / "plugins.txt")
    (folder / NOTE).write_text(json.dumps(note, indent=1), encoding="utf-8")
    ttw = sum("Tale of Two Wastelands" in k for k in note)
    print("%d files linked, %d of them from Tale of Two Wastelands" % (len(note), ttw))


def check(folder):
    note = json.loads((folder / NOTE).read_text(encoding="utf-8"))
    bad = [k for k, (size, when) in note.items()
           if not os.path.exists(k) or [os.stat(k).st_size, os.stat(k).st_mtime_ns] != [size, when]]
    print("changed: " + ", ".join(bad) if bad else "all %d real files are as they were" % len(note))
    return 1 if bad else 0


def drop(folder):
    if not (folder / NOTE).exists():
        sys.exit("%s was not made by this tool" % folder)
    if check(folder):
        sys.exit("not dropped")
    shutil.rmtree(folder)
    print("dropped")


def main(a):
    if len(a) < 2 or a[0] not in ("make", "mixed", "check", "drop"):
        sys.exit(__doc__)
    folder = Path(a[1])
    if a[0] in ("make", "mixed"):
        return make(folder, a[a.index("--profile") + 1] if "--profile" in a else "TTW VR", a[0] == "mixed")
    return check(folder) if a[0] == "check" else drop(folder)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]) or 0)
