"""How much detail is in a far view (LOD) of one world: the picture size of the land and the points of its models.

    python far_view_compare.py <world> <label> <folder> [<folder> ...]

The folders are searched in the order given; for a file that is in several, the LAST one wins (loose files and .bsa
archives alike), as in the game. Reads only. Worlds: wasteland (Capital Wasteland), wastelandnv (Mojave).
"""
import collections
import os
import re
import statistics
import struct
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sway_trees'))
from bsa import Bsa  # noqa: E402

GEOMETRY = {b'NiTriShapeData', b'NiTriStripsData'}


def points(nif):
    """Corner points of every shape in a Fallout 3 / New Vegas model, from the block list in its header."""
    p = nif.index(b'\n') + 1
    ver, = struct.unpack_from('<I', nif, p)
    if ver != 0x14020007:
        raise ValueError('model version %x' % ver)
    nblocks, = struct.unpack_from('<I', nif, p + 9)
    p += 17                                      # version, byte order, user version, blocks, user version 2
    for _ in range(3):                           # three short strings: who made it and how
        p += 1 + nif[p]
    ntypes, = struct.unpack_from('<H', nif, p)
    p += 2
    types = []
    for _ in range(ntypes):
        n, = struct.unpack_from('<I', nif, p)
        types.append(nif[p + 4:p + 4 + n])
        p += 4 + n
    kinds = struct.unpack_from('<%dH' % nblocks, nif, p)
    p += 2 * nblocks
    sizes = struct.unpack_from('<%dI' % nblocks, nif, p)
    p += 4 * nblocks
    nstr, = struct.unpack_from('<I', nif, p)
    p += 8
    for _ in range(nstr):
        n, = struct.unpack_from('<I', nif, p)
        p += 4 + n
    ngroups, = struct.unpack_from('<I', nif, p)
    p += 4 + 4 * ngroups
    total = 0
    for k, size in zip(kinds, sizes):
        if types[k & 0x7fff] in GEOMETRY:
            total += struct.unpack_from('<H', nif, p + 4)[0]
        p += size
    return total


def collect(folders, world):
    """{path: function that reads it}, the last folder winning."""
    want = re.compile(r'landscape\\lod\\%s\\' % re.escape(world))
    out, twice = {}, 0
    for root in folders:
        here = {}
        for name in sorted(os.listdir(root)):
            if name.lower().endswith('.bsa'):
                b = Bsa(os.path.join(root, name))
                here.update({n: (b.get, n) for n in b.names if want.search(n)})
        for d, _, ns in os.walk(root):
            for n in ns:
                rel = os.path.relpath(os.path.join(d, n), root).lower()
                if want.search(rel):
                    here[rel] = (lambda q: open(q, 'rb').read(), os.path.join(d, n))
        twice += len(out.keys() & here.keys())
        out.update(here)
    return out, twice


def main():
    world, label, folders = sys.argv[1].lower(), sys.argv[2], sys.argv[3:]
    files, twice = collect(folders, world)
    land, side, models, pts, odd = collections.Counter(), {}, collections.Counter(), collections.Counter(), []
    for path, (read, arg) in files.items():
        m = re.search(r'level(\d+)', path)
        level = int(m.group(1)) if m else 0
        blob = read(arg)
        if path.endswith('.dds'):
            h, w = struct.unpack_from('<II', blob, 12)
            what = 'normal' if '\\normals\\' in path else 'land' if '\\diffuse\\' in path else 'objects'
            side.setdefault((what, level), []).append(max(w, h))
        elif path.endswith('.nif'):
            what = 'objects' if '\\blocks\\' in path else 'land'
            try:
                n = points(blob)
            except (ValueError, struct.error, IndexError) as e:
                odd.append((path, str(e)))
                continue
            models[what, level] += 1
            pts[what, level] += n
        else:
            land[os.path.splitext(path)[1]] += 1
    print('== %s, %s: %d files (%d of them in more than one place)' % (world, label, len(files), twice))
    for k in sorted(side):
        print('   picture %-8s level %-2d %5d files, side middle %5d, biggest %5d' % (*k, len(side[k]), statistics.median(side[k]), max(side[k])))
    for k in sorted(models):
        print('   model   %-8s level %-2d %5d files, %10d points' % (*k, models[k], pts[k]))
    print('   other', dict(land), 'not read', len(odd), odd[:2])


if __name__ == '__main__':
    main()
