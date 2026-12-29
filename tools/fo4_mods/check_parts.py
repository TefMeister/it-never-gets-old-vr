"""Looks a finished build over before (or after) it goes into Mod Organizer: NV Combat's animations, NV Workshop's pieces.

    python check_parts.py <built folder> [more folders that belong to it, for example mods/NV Workshop]

1. every file is whole enough to open (not empty, the right first bytes);
2. the plugins' masters are all in the profile;
3. every picture a model names is in the build, in a ticked mod or in an archive the list loads;
4. which files would replace one of a ticked mod.
Reads only. Ends with 1 when 1 or 2 finds something; 3 and 4 are lists to look at.
"""
import re
import struct
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from game_view import MO, layers          # noqa: E402

PROFILE = "TTW VR"
HEAD = {".nif": b"Gamebryo File Format", ".kf": b"Gamebryo File Format", ".dds": b"DDS ", ".esp": b"TES4", ".esm": b"TES4",
        ".wav": b"RIFF", ".ogg": b"OggS"}
PICTURE = re.compile(rb"(?i)(?:data\\)?(?:textures\\)[a-z0-9_ \-\\.'()&+]{2,200}?\.dds")
SHOW = 12


def archive_names(path):
    with open(path, "rb") as f:
        magic, ver, off, flags, nfold, nfile, _a, _b, _c = struct.unpack("<4sIIIIIIII", f.read(36))
        if magic != b"BSA\0" or ver != 104:
            return set()
        f.seek(off)
        counts = [struct.unpack("<QII", f.read(16))[1] for _ in range(nfold)]
        folders = []
        for count in counts:
            folder = f.read(f.read(1)[0]).rstrip(b"\0").decode("latin1").lower()
            folders += [folder] * count
            f.seek(16 * count, 1)
        names = f.read(nfile * 260).split(b"\0")
    return {d + "\\" + n.decode("latin1").lower() for d, n in zip(folders, names)}


def files(folder):
    return {str(f.relative_to(folder)).lower().replace("/", "\\"): f for f in Path(folder).rglob("*") if f.is_file()}


def masters(path):
    with open(path, "rb") as f:
        size = struct.unpack("<4sI", f.read(8))[1]
        f.seek(24)
        d, at, out = f.read(size), 0, []
    while at + 6 <= len(d):
        kind, n = struct.unpack_from("<4sH", d, at)
        if kind == b"MAST":
            out.append(d[at + 6:at + 6 + n].rstrip(b"\0").decode("cp1252"))
        at += 6 + n
    return out


def main(built, extra):
    mine, bad = files(built), 0
    print("%d files, %.0f MB: %s" % (len(mine), sum(f.stat().st_size for f in mine.values()) / 1e6,
                                      dict(Counter(f.suffix.lower() for f in mine.values()).most_common())))
    broken = [n for n, f in mine.items() if not f.stat().st_size
              or (f.suffix.lower() in HEAD and not open(f, "rb").read(20).startswith(HEAD[f.suffix.lower()]))]
    print("not whole: %d %s" % (len(broken), broken[:SHOW]))
    bad += len(broken)

    listed = (MO / "profiles" / PROFILE / "plugins.txt").read_text(encoding="utf-8-sig").splitlines()
    order = [ln.strip().lower() for ln in listed if ln.strip() and not ln.startswith("#")]
    for n, f in mine.items():
        if f.suffix.lower() in (".esp", ".esm"):
            need = masters(f)
            gone = [m for m in need if m.lower() not in order]
            print("%s asks for %s; not in the profile: %s" % (n, need, gone))
            bad += len(gone)

    loose, archives = {}, set()
    for layer in layers(PROFILE):
        if not layer.is_dir():
            continue
        for part in ("textures", "meshes", "sound", "nvse", "menus"):
            for n in files(layer / part) if (layer / part).is_dir() else ():
                loose[part + "\\" + n] = layer.name
        for a in layer.glob("*.bsa"):
            archives |= archive_names(a)
    have = set(mine) | set(loose) | archives
    for e in extra:
        have |= set(files(e))
    asked = {}
    for n, f in mine.items():
        if f.suffix.lower() == ".nif":
            for m in PICTURE.finditer(f.read_bytes()):
                t = m.group(0).decode("latin1").lower()
                asked.setdefault(t[5:] if t.startswith("data\\") else t, n)
    lost = {t: n for t, n in asked.items() if t not in have}
    print("pictures named by the models: %d; found nowhere: %d" % (len(asked), len(lost)))
    for t, n in list(lost.items())[:SHOW]:
        print("   %s   (in %s)" % (t, n))
    over = {n: loose[n] for n in mine if n in loose}
    print("would replace loose files of ticked mods: %d %s" % (len(over), dict(Counter(over.values()))))
    for n in list(over)[:SHOW]:
        print("   %s   (%s)" % (n, over[n]))
    print("would replace files in archives: %d" % len([n for n in mine if n in archives]))
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(Path(sys.argv[1]), sys.argv[2:]))
