"""Where does one far view (LOD) have buildings, rocks or trees and the other nothing? Spot by spot on the map.

    python far_view_places.py <world> <folder A> <folder B> [--list 12]

Every corner point of the far objects is put on a grid of SPOT units (1 unit = 1.4 cm, so 1024 = about 15 m); a spot
counts when at least LEAST points stand on it. Prints how many spots both have, only A, only B, and the biggest gaps in
map cells with the height of what stands there. Folders hold loose files or .bsa archives. Reads only.
"""
import argparse
import collections
import os
import re
import struct
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from far_view_compare import GEOMETRY, collect  # noqa: E402

SPOT = 1024
CELL = 4096
LEAST = 8
NAME = re.compile(r'level4.*?x(-?\d+)\.y(-?\d+)')


def blocks(nif):
    """[(kind, bytes)] of every block of a version 20.2.0.7 model."""
    p = nif.index(b'\n') + 1
    ver, = struct.unpack_from('<I', nif, p)
    if ver != 0x14020007:
        raise ValueError('model version %x' % ver)
    n, = struct.unpack_from('<I', nif, p + 9)
    p += 17
    for _ in range(3):
        p += 1 + nif[p]
    nt, = struct.unpack_from('<H', nif, p)
    p += 2
    types = []
    for _ in range(nt):
        k, = struct.unpack_from('<I', nif, p)
        types.append(nif[p + 4:p + 4 + k])
        p += 4 + k
    kinds = struct.unpack_from('<%dH' % n, nif, p)
    p += 2 * n
    sizes = struct.unpack_from('<%dI' % n, nif, p)
    p += 4 * n
    ns, = struct.unpack_from('<I', nif, p)
    p += 8
    for _ in range(ns):
        k, = struct.unpack_from('<I', nif, p)
        p += 4 + k
    ng, = struct.unpack_from('<I', nif, p)
    p += 4 + 4 * ng
    out = []
    for k, s in zip(kinds, sizes):
        out.append((types[k & 0x7fff], nif[p:p + s]))
        p += s
    return out


def placed(b):
    """(where, turn, size, the end of the part every placed thing has) of a node or shape block."""
    extra, = struct.unpack_from('<I', b, 4)
    p = 8 + 4 * extra + 4 + 4
    v = struct.unpack_from('<13f', b, p)
    p += 52
    props, = struct.unpack_from('<I', b, p)
    return np.array(v[:3]), np.array(v[3:12]).reshape(3, 3), v[12], p + 4 + 4 * props + 4


def corners(nif):
    """All corner points of a model in its own space, every parent's place counted in."""
    bs = blocks(nif)
    parent = {}
    for i, (k, b) in enumerate(bs):
        if k.endswith(b'Node'):
            _, _, _, p = placed(b)
            n, = struct.unpack_from('<I', b, p)
            for c in struct.unpack_from('<%di' % n, b, p + 4):
                parent[c] = i
    out = []
    for i, (k, b) in enumerate(bs):
        if k not in (b'NiTriShape', b'NiTriStrips', b'BSSegmentedTriShape'):
            continue
        t, r, s, p = placed(b)
        data, = struct.unpack_from('<i', b, p)
        if data < 0 or bs[data][0] not in GEOMETRY:
            continue
        d = bs[data][1]
        n, = struct.unpack_from('<H', d, 4)
        if not n or not d[8]:
            continue
        v = np.frombuffer(d, '<f4', 3 * n, 9).reshape(-1, 3).astype(float)
        v = v @ r.T * s + t
        while i in parent:
            i = parent[i]
            t, r, s, _ = placed(bs[i][1])
            v = v @ r.T * s + t
        out.append(v)
    return np.concatenate(out) if out else np.zeros((0, 3))


def spots(folder, world):
    """{(x, y) spot: (points, lowest, highest)} in world units."""
    files, _ = collect([folder], world)
    count, low, high, reach = collections.Counter(), {}, {}, []
    for path, (read, arg) in files.items():
        if '\\blocks\\' not in path or not path.endswith('.nif'):
            continue
        m = NAME.search(path)
        if not m:
            continue
        v = corners(read(arg))
        if not len(v):
            continue
        at = np.array([int(m.group(1)), int(m.group(2))]) * CELL
        reach.append((*v[:, :2].min(0) - at, *v[:, :2].max(0) - at))
        g = np.floor(v[:, :2] / SPOT).astype(int)
        keys, back, n = np.unique(g, axis=0, return_inverse=True, return_counts=True)
        back = back.ravel()
        lo, hi = np.full(len(keys), np.inf), np.full(len(keys), -np.inf)
        np.minimum.at(lo, back, v[:, 2])
        np.maximum.at(hi, back, v[:, 2])
        for k, c, a, b in zip(map(tuple, keys), n, lo, hi):
            count[k] += int(c)
            low[k], high[k] = min(low.get(k, a), a), max(high.get(k, b), b)
    # the points must lie in the square their file is named for (4 cells), give or take what sticks out
    r = np.median(np.array(reach), axis=0)
    return {k: (c, low[k], high[k]) for k, c in count.items() if c >= LEAST}, r, len(reach)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('world')
    ap.add_argument('a')
    ap.add_argument('b')
    ap.add_argument('--list', type=int, default=12)
    o = ap.parse_args()
    (A, ra, na), (B, rb, nb) = spots(o.a, o.world.lower()), spots(o.b, o.world.lower())
    print('== %s: A %d files, B %d files; middle reach from the named corner, A %s, B %s' % (o.world, na, nb, ra.round(), rb.round()))
    both = A.keys() & B.keys()
    print('spots of %d units: A %d, B %d, both %d, only A %d, only B %d' % (SPOT, len(A), len(B), len(both), len(A) - len(both), len(B) - len(both)))
    for name, X, Y in (('A', A, B), ('B', B, A)):
        gaps = collections.defaultdict(lambda: [0, 0, 0])
        near = {(x + i, y + j) for x, y in Y for i in (-1, 0, 1) for j in (-1, 0, 1)}
        alone = [k for k in X if k not in near]
        print('only %s, with nothing of the other within one spot: %d spots, %d points' % (name, len(alone), sum(X[k][0] for k in alone)))
        for k in alone:
            c = (k[0] * SPOT // CELL, k[1] * SPOT // CELL)
            n, lo, hi = X[k]
            gaps[c][0] += 1
            gaps[c][1] += n
            gaps[c][2] = max(gaps[c][2], hi - lo)
        for c, (n, pts, h) in sorted(gaps.items(), key=lambda q: (-q[1][0] * min(q[1][2], 3000), q[0]))[:o.list]:
            print('   cell %4d,%4d: %2d of 16 spots, %6d points, up to %5d units high' % (*c, n, pts, h))


if __name__ == '__main__':
    main()
