"""One "Fallout - Meshes.bsa" with the people's and the deathclaw's animations as OUR list plays them (2026-12-29, FO-118).

NV Combat's Animation Builder 0.1.0 reads only that one archive. In Tale of Two Wastelands 34 of the animations it wants are not
in it but in TTW's and the DLCs' archives, and it stops ("KeyError: ...\\1hpaimis.kf"); 193 others are changed ones.
This writes an archive of that name, only for the builder, never for the game.

    python people_archive.py <view folder of game_view.py> <new folder for the archive>
"""
import struct
import sys
import zlib
from pathlib import Path

MODS = Path("C:/Modlists/TTW VR/mods")
FOLDERS = ("meshes\\characters\\_male", "meshes\\characters\\_1stperson", "meshes\\creatures\\deathclaw")
# Weakest first. An archive with a .override file beside it wins over those without, in the plugins' own order.
PLAIN = ["DeadMoney - Main.bsa", "Fallout3 - Meshes.bsa", "Fallout - Meshes.bsa", "Update.bsa"]
OVERRIDE = ["HonestHearts - Main.bsa", "OldWorldBlues - Main.bsa", "LonesomeRoad - Main.bsa", "GunRunnersArsenal - Main.bsa",
            "BrokenSteel - Main.bsa", "TaleOfTwoWastelands - Main.bsa", "YUPTTW - Main.bsa"]
LEAVE = {"skeleton.nif"}        # a loose one is the VR mod's own body: the builder was made for the game's bones


def wanted(folder):
    return any(folder == f or folder.startswith(f + "\\") for f in FOLDERS)


def read(path):
    """{full name: bytes} of the wanted folders of a version 104 archive"""
    out = {}
    with open(path, "rb") as f:
        magic, ver, off, flags, nfold, _n, _a, _b, _c = struct.unpack("<4sIIIIIIII", f.read(36))
        if magic != b"BSA\0" or ver != 104:
            sys.exit("%s: not a version 104 archive" % path)
        f.seek(off)
        counts = [struct.unpack("<QII", f.read(16))[1] for _ in range(nfold)]
        rows = []
        for count in counts:
            folder = f.read(f.read(1)[0]).rstrip(b"\0").decode("latin1").lower()
            rows += [(folder,) + struct.unpack("<QII", f.read(16))[1:] for _ in range(count)]
        names = f.read(sum(1 for _ in rows) * 260).split(b"\0")
        for (folder, size, at), name in zip(rows, names):
            if not wanted(folder):
                continue
            packed = bool(flags & 4) != bool(size & 0x40000000)
            size &= 0x3FFFFFFF
            f.seek(at)
            if flags & 0x100:
                n = f.read(1)[0]
                f.read(n)
                size -= n + 1
            d = f.read(size)
            out[folder + "\\" + name.decode("latin1").lower()] = zlib.decompress(d[4:]) if packed else d
    return out


def write(path, files):
    """a plain, unpacked version 104 archive; the hashes stay 0, so the game itself could not use it"""
    tree = {}
    for name in sorted(files):
        folder, file = name.rsplit("\\", 1)
        tree.setdefault(folder, []).append(file)
    folder_text = sum(len(d) + 1 for d in tree)
    file_text = sum(len(n) + 1 for ns in tree.values() for n in ns)
    data_at = 36 + 16 * len(tree) + folder_text + len(tree) + 16 * len(files) + file_text
    heads, blocks, blob, at = b"", b"", [], data_at
    for d, ns in tree.items():
        heads += struct.pack("<QII", 0, len(ns), 0)
        blocks += bytes([len(d) + 1]) + d.encode("latin1") + b"\0"
        for n in ns:
            body = files[d + "\\" + n]
            blocks += struct.pack("<QII", 0, len(body), at)
            blob.append(body)
            at += len(body)
    names = b"".join(n.encode("latin1") + b"\0" for ns in tree.values() for n in ns)
    head = struct.pack("<4sIIIIIIII", b"BSA\0", 104, 36, 3, len(tree), len(files), folder_text, file_text, 1)
    with open(path, "wb") as f:
        f.write(head + heads + blocks + names + b"".join(blob))


def main(view, out):
    data, files = Path(view) / "Data", {}
    for a in PLAIN + OVERRIDE:
        got = read(data / a) if (data / a).exists() else {}
        new = [n for n in got if files.get(n) != got[n]]
        print("%-34s %5d files, %4d new or different" % (a, len(got), len(new)))
        files.update(got)
    on = [ln[1:].strip() for ln in (MODS.parent / "profiles/TTW VR/modlist.txt").read_text(encoding="utf-8").splitlines() if ln[:1] == "+"]
    loose = {}
    for m in reversed(on):
        for d in FOLDERS:
            for f in (MODS / m / d.replace("\\", "/")).rglob("*") if (MODS / m / d.replace("\\", "/")).is_dir() else ():
                if f.is_file() and f.suffix.lower() in (".kf", ".nif") and f.name.lower() not in LEAVE:
                    name = str(f.relative_to(MODS / m)).lower().replace("/", "\\")
                    files[name] = f.read_bytes()
                    loose[m] = loose.get(m, 0) + 1
    print("loose files: %s" % loose)
    out = Path(out)
    out.mkdir(parents=True)
    write(out / "Fallout - Meshes.bsa", files)
    back = read(out / "Fallout - Meshes.bsa")
    assert back == files, "the archive does not read back the same"
    print("written and read back: %d files, %.0f MB" % (len(files), (out / "Fallout - Meshes.bsa").stat().st_size / 1e6))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
