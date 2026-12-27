"""groves.py -- where do the trees with joints stand densest? The spots to measure speed and to look at them.

    python groves.py [--reach 3000] [--top 12]

Reads the connector's record index and the plugin files (like tools/tree_list.py). One line per spot: world, place, the
copies within reach, what they cost to draw together, and which kinds. Reading only.
"""
import bisect
import os
import sqlite3
import struct
import sys
import zlib
from collections import Counter, defaultdict

import numpy as np
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(os.path.expanduser('~'), r'github-backups\_outside\fnv-mcp\bridge\state\fnv\records.sqlite')
DELETED, PACKED, WORLD_CHILDREN = 0x20, 0x40000, 1


def subrecords(b, off, want):
    size, flags = struct.unpack_from('<II', b, off + 4)
    data = b[off + 24:off + 24 + size]
    if flags & PACKED:
        data = zlib.decompress(data[4:])
    out, i = {}, 0
    while i + 6 <= len(data):
        t, s = struct.unpack_from('<4sH', data, i)
        i += 6
        if t in want:
            out.setdefault(t, data[i:i + s])
        i += s
    return flags, out


def worlds(b):
    """[(start, end, world form id)] of every worldspace's children."""
    out, off = [], 24 + struct.unpack_from('<I', b, 4)[0]
    while off < len(b):
        size, label = struct.unpack_from('<I4s', b, off + 4)
        if label == b'WRLD':
            i, end = off + 24, off + size
            while i < end:
                kind, s = struct.unpack_from('<4sI', b, i)
                if kind == b'GRUP':
                    world, g = struct.unpack_from('<Ii', b, i + 8)
                    if g == WORLD_CHILDREN:
                        out.append((i, i + s, world))
                    i += s
                else:
                    i += 24 + s
        off += size
    return out


def main():
    a = sys.argv[1:]
    reach = float(a[a.index('--reach') + 1]) if '--reach' in a else 3000.0
    top = int(a[a.index('--top') + 1]) if '--top' in a else 12
    cost = {}
    for l in open(os.path.join(HERE, 'trees.tsv'), encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if not l.startswith('#') and not f[4]:
            cost[f[0]] = int(f[3])
    c = sqlite3.connect('file:' + DB + '?mode=ro', uri=True)
    files = {i: (p, n.lower()) for i, p, n in c.execute('select id,path,name from files')}
    data = {i: open(p, 'rb').read() for i, (p, _) in files.items()}
    masters = {i: [m.lower() for m in _masters(b)] + [files[i][1]] for i, b in data.items()}
    spans = {i: worlds(b) for i, b in data.items()}

    def last(kinds):
        w = {}
        for fid, owner, local, off in c.execute('select file,owner,local,offset from records where type in (%s)' % ','.join('?' * len(kinds)), kinds):
            if (owner, local) not in w or fid > w[owner, local][0]:
                w[owner, local] = (fid, off)
        return w
    base = {}
    for k, (fid, off) in last(('STAT', 'TREE')).items():
        _, s = subrecords(data[fid], off, {b'MODL'})
        m = 'meshes\\' + s.get(b'MODL', b'').split(b'\0')[0].decode('latin-1').lstrip('\\').lower()
        if m in cost:
            base[k] = m
    names = {}
    for k, (fid, off) in last(('WRLD',)).items():
        names[k] = subrecords(data[fid], off, {b'EDID'})[1].get(b'EDID', b'?').split(b'\0')[0].decode()
    spots = defaultdict(list)
    for fid, b in data.items():
        starts = [s[0] for s in spans[fid]]
        for owner, local, off in c.execute("select owner,local,offset from records where type='REFR' and file=?", (fid,)):
            i = bisect.bisect_right(starts, off) - 1
            if i < 0 or off >= spans[fid][i][1]:
                continue
            fl, s = subrecords(b, off, {b'NAME', b'DATA'})
            if fl & DELETED or b'NAME' not in s or b'DATA' not in s:
                continue
            n, w = struct.unpack('<I', s[b'NAME'][:4])[0], spans[fid][i][2]
            ms = masters[fid]
            key = (ms[min(n >> 24, len(ms) - 1)], n & 0xFFFFFF)
            if key in base:
                world = names.get((ms[min(w >> 24, len(ms) - 1)], w & 0xFFFFFF), hex(w))
                spots[world].append((struct.unpack('<3f', s[b'DATA'][:12]), base[key], (owner, local)))
    for world, refs in sorted(spots.items(), key=lambda x: -len(x[1])):
        refs = list({r[2]: r for r in refs}.values())
        p = np.array([r[0] for r in refs])
        w = np.array([cost[r[1]] for r in refs], float)
        near = cKDTree(p[:, :2]).query_ball_point(p[:, :2], reach)
        total = np.array([w[n].sum() for n in near])
        used = np.zeros(len(p), bool)
        print('%s: %d copies' % (world, len(p)))
        for _ in range(top if world in ('WastelandNV', 'Wasteland') else 2):
            t = np.where(used, 0, total)
            i = int(t.argmax())
            if t[i] < 30:
                break
            kinds = Counter(refs[j][1].split('\\')[-1][:-4] for j in near[i])
            print('  %4d copies %5d draws at (%.0f, %.0f, %.0f) by %s:%06X: %s' % (len(near[i]), t[i], *p[i], *refs[i][2], ', '.join('%d %s' % (n, k) for k, n in kinds.most_common(4))))
            used |= np.linalg.norm(p[:, :2] - p[i, :2], axis=1) < 3 * reach


def _masters(b):
    data, i = b[24:24 + struct.unpack_from('<I', b, 4)[0]], 0
    while i + 6 <= len(data):
        t, s = struct.unpack_from('<4sH', data, i)
        i += 6
        if t == b'MAST':
            yield data[i:i + s].split(b'\0')[0].decode('latin-1')
        i += s


if __name__ == '__main__':
    main()
