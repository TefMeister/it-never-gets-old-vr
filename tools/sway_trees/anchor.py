"""anchor.py -- how much each corner of a swaying tree follows its joint (FO-024).

Tefa, 2026-12-28: "the cut off point where the joint is, that spot must always stay anchored and move from that point
onward". So a corner is not simply "on a joint": it follows its branch by a share that is 0 where the branch meets the
trunk and grows to 1 further out. Leaves that sit on a limb move exactly as the limb does at that spot, and corners of
different pieces that share a place always move as one.
"""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

HOLD = 1.0              # units (1.4 cm) beyond where the branch begins: all of that stays still
BEND = 0.4              # the first part of a branch, as a share of its length, over which the movement grows to full
OFF_TRUNK = (8.0, 40.0) # ... and never full closer to the trunk than a quarter of the branch, between these limits
ON_LIMB = 1.5           # a leaf corner this close to a limb sits on it
SAME_PLACE = 1.0        # corners of two pieces this close are one place
WEIGHTS = 4
LEAST = 0.004           # smaller shares than this are dropped


def closest(p, a, b, c):
    """The closest point of each triangle to its point, as shares of the three corners (Ericson's method)."""
    ab, ac, ap = b - a, c - a, p - a
    d1, d2 = (ab * ap).sum(1), (ac * ap).sum(1)
    bp = p - b
    d3, d4 = (ab * bp).sum(1), (ac * bp).sum(1)
    cp = p - c
    d5, d6 = (ab * cp).sum(1), (ac * cp).sum(1)
    va, vb, vc = d3 * d6 - d5 * d4, d5 * d2 - d1 * d6, d1 * d4 - d3 * d2
    with np.errstate(divide='ignore', invalid='ignore'):
        s = 1.0 / (va + vb + vc)
        v, w = vb * s, vc * s
        out = np.stack([1 - v - w, v, w], 1)
        z = np.zeros(len(p))

        def put(m, *x):
            out[m] = np.stack(x, 1)[m]
        t = (d4 - d3) / ((d4 - d3) + (d5 - d6))
        put((va <= 0) & (d4 - d3 >= 0) & (d5 - d6 >= 0), z, 1 - t, t)
        t = d2 / (d2 - d6)
        put((vb <= 0) & (d2 >= 0) & (d6 <= 0), 1 - t, z, t)
        t = d1 / (d1 - d3)
        put((vc <= 0) & (d1 >= 0) & (d3 <= 0), 1 - t, t, z)
    put((d6 >= 0) & (d5 <= d6), z, z, z + 1)
    put((d3 >= 0) & (d4 <= d3), z, z + 1, z)
    put((d1 <= 0) & (d2 <= 0), z + 1, z, z)
    return np.nan_to_num(out)


class Surface:
    """Exact distance from points to a set of faces."""
    STEP, NEAR = 6.0, 24

    def __init__(self, v, t):
        self.v, self.t = v, t
        a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]
        self.n = np.cross(b - a, c - a)
        longest = np.max([np.linalg.norm(x, axis=1) for x in (a - b, b - c, c - a)], axis=0)
        k = np.clip(np.ceil(longest / self.STEP).astype(int), 1, 60)
        pts, face = [], []
        for n in np.unique(k):
            m = np.where(k == n)[0]
            for i in range(n + 1):
                for j in range(n + 1 - i):
                    pts.append((a[m] * i + b[m] * j + c[m] * (n - i - j)) / n)
                    face.append(m)
        self.face = np.concatenate(face)
        self.tree = cKDTree(np.concatenate(pts))

    def query(self, p):
        """Per point: distance, face, shares of the face's corners, on which side of the face (below 0 = behind it)."""
        k = min(self.NEAR, self.tree.n)
        near = self.face[self.tree.query(p, k)[1].reshape(len(p), k)]
        best = np.full(len(p), np.inf)
        face, share = np.zeros(len(p), int), np.zeros((len(p), 3))
        for q in range(k):
            f = near[:, q]
            tri = self.v[self.t[f]]
            s = closest(p, tri[:, 0], tri[:, 1], tri[:, 2])
            d = np.linalg.norm(p - (tri * s[:, :, None]).sum(1), axis=1)
            m = d < best
            best[m], face[m], share[m] = d[m], f[m], s[m]
        at = (self.v[self.t[face]] * share[:, :, None]).sum(1)
        return best, face, share, ((p - at) * self.n[face]).sum(1)


def smooth(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def trunk_surface(c):
    sh, ps = c['shapes'], c['pieces']
    v, t, n = [], [], 0
    for i in sorted(c['trunk']):
        s = sh[ps[i]['shape']]
        v.append(s['v']); t.append(ps[i]['tris'] + n); n += len(s['v'])
    return Surface(np.concatenate(v), np.concatenate(t))


def trunk_distance(surface, p):
    """0 inside the trunk. A point behind the nearest face counts as inside."""
    d, _, _, side = surface.query(p)
    return np.where(side < 0, 0.0, d)


def follow(c):
    """Shares per corner of the whole tree, all shapes after each other: a matrix corners x joints (0 = the still one)."""
    sh, ps = c['shapes'], c['pieces']
    start = np.cumsum([0] + [len(s['v']) for s in sh])
    v = np.concatenate([s['v'] for s in sh])
    W = np.zeros((len(v), len(c['branches']) + 1), np.float64)
    W[:, 0] = 1.0
    trunk = trunk_surface(c)
    held = np.zeros(len(v), bool)                       # touches the trunk: nothing may move it any more
    ids_of = [start[p['shape']] + p['verts'] for p in ps]
    used = np.zeros(len(v), bool)
    piece = np.full(len(v), -1)
    for i, p in enumerate(ps):
        used[start[p['shape']] + np.unique(p['tris'])] = True
        piece[ids_of[i]] = i
    for i in c['trunk']:
        held[ids_of[i]] = True
    for k, b in enumerate(c['branches'], 1):
        for foot in b['feet']:
            ids = np.concatenate([ids_of[m] for m in foot['members']])
            d = trunk_distance(trunk, v[ids])
            begins = d[used[ids]].min() + HOLD
            out = np.linalg.norm(v[ids] - foot['pivot'], axis=1)
            w = smooth(out / (BEND * foot['length'])) * smooth((d - begins) / np.clip(0.25 * foot['length'], *OFF_TRUNK))
            W[ids, k], W[ids, 0] = w, 1 - w
            held[ids] |= d <= begins
    leaf = np.array([p['alpha'] for p in ps])
    trunk_piece = np.isin(np.arange(len(ps)), list(c['trunk']))
    solid = [i for i in range(len(ps)) if not leaf[i] and not trunk_piece[i]]
    fixed = held.copy()
    join(v, W, np.where(used & ~leaf[piece])[0], fixed)
    if solid:                                           # leaves on a limb: as the limb moves right there
        t = np.concatenate([ps[i]['tris'] + start[ps[i]['shape']] for i in solid])
        on = np.where(used & leaf[piece] & ~held)[0]
        if len(on):
            d, face, share, _ = Surface(v, t).query(v[on])
            m = d <= ON_LIMB
            W[on[m]] = (W[t[face[m]]] * share[m][:, :, None]).sum(1)
            fixed[on[m]] = True
    fixed |= used & ~leaf[piece]
    join(v, W, np.where(used)[0], fixed)
    W[np.argsort(np.argsort(-W, 1, 'stable'), 1) >= WEIGHTS] = 0      # the four largest shares
    W[W < LEAST] = 0
    W /= W.sum(1, keepdims=True)
    return [W[a:b] for a, b in zip(start, start[1:])]


def join(v, W, ids, fixed):
    """Corners that share a place move as one: as the ones already settled do, else as all of them do on average."""
    if len(ids) < 2:
        return
    pr = cKDTree(v[ids]).query_pairs(SAME_PLACE, output_type='ndarray')
    if not len(pr):
        return
    n, lab = connected_components(coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(len(ids),) * 2), directed=False)
    many = np.bincount(lab)[lab] > 1
    ids, lab = ids[many], lab[many]
    has = np.bincount(lab, fixed[ids], n) > 0
    count = np.where(has[lab], fixed[ids], True).astype(float)
    total = np.zeros((n, W.shape[1]))
    np.add.at(total, lab, W[ids] * count[:, None])
    W[ids] = (total / np.maximum(np.bincount(lab, count, n), 1)[:, None])[lab]
