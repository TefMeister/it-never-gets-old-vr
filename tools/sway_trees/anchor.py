"""anchor.py -- how much each corner of a swaying tree follows its joint (FO-024).

Tefa, 2026-12-28: "the cut off point where the joint is, that spot must always stay anchored and move from that point
onward". So a corner is not simply "on a joint": it follows its branch by a share that is 0 where the branch meets the
trunk and grows to 1 further out. This gives every corner the share its own branch would like; settle.py then makes
pieces that meet go the same way.
"""
import numpy as np
from scipy.spatial import cKDTree

GROUND_SHARE = 0.08     # the lowest part of the tree: nothing solid moves there
HOLD = 1.0              # units (1.4 cm) beyond where the branch begins: all of that stays still
BEND = 0.4              # the first part of a branch, as a share of its length, over which the movement grows to full
WOOD_BEND = 0.85        # ... and of a limb that is one with the trunk: it bends over nearly all of its length
OFF_TRUNK = (8.0, 40.0) # ... and never full closer to the trunk than a quarter of the branch, between these limits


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
    tree = c['tree']
    return Surface(tree.v, tree.t[np.isin(tree.face_of, list(c['trunk']))])


def trunk_distance(surface, p):
    """0 inside the trunk. A point behind the nearest face counts as inside."""
    d, _, _, side = surface.query(p)
    return np.where(side < 0, 0.0, d)


def start_shares(c):
    """Shares per corner as each branch would like them, before the meetings are looked at, and which corners are held.
    All shapes after each other, corners x joints; column 0 is the still one."""
    tree, ps = c['tree'], c['pieces']
    v = tree.v
    W = np.zeros((len(v), len(c['branches']) + 1), np.float64)
    W[:, 0] = 1.0
    held = np.zeros(len(v), bool)                       # touches the trunk: nothing may move it any more
    for i in c['trunk']:
        held[tree.ids[i]] = True
    if c['lump']:
        lump_shares(c, W, held)
        return without_shader(c, W, held)
    trunk = None if c['planted'] else trunk_surface(c)
    for k, b in enumerate(c['branches'], 1):
        for foot in b['feet']:
            ids = np.concatenate([tree.ids[m] for m in foot['members']])
            d = v[ids, 2] - v[tree.used, 2].min() if c['planted'] else trunk_distance(trunk, v[ids])
            if c['planted'] and d.min() > HOLD:         # a picture that begins higher up goes with those below it
                W[ids, k] = smooth(d / (BEND * foot['length']))
                W[ids, 0] = 1 - W[ids, k]
                continue
            begins = d.min() + HOLD
            out = np.linalg.norm(v[ids] - foot['pivot'], axis=1)
            w = smooth(out / (BEND * foot['length'])) * smooth((d - begins) / np.clip(0.25 * foot['length'], *OFF_TRUNK))
            W[ids, k], W[ids, 0] = w, 1 - w
            held[ids] |= d <= begins
    # held too: roots, pictures laid on the trunk or on water, and whatever solid there is at the foot of the tree
    loose = {m for b in c['branches'] + c['still'] if not b['rooted'] for m in b['members']}
    z = v[tree.used, 2]
    foot = z.min() + GROUND_SHARE * np.ptp(z)
    for i, p in enumerate(ps):
        if i not in loose:
            held[tree.ids[i]] = True
        elif not p['alpha']:
            held[tree.ids[i]] |= v[tree.ids[i], 2] < foot
    if trunk:                                           # and any corner that touches the trunk, also of what has no branch
        for b in c['still']:
            ids = np.concatenate([tree.ids[m] for m in b['members']])
            held[ids] |= trunk_distance(trunk, v[ids]) <= HOLD
    return without_shader(c, W, held)


def without_shader(c, W, held):
    """A mesh without the shader that joints need cannot be moved at all."""
    for s, a, b in zip(c['shapes'], c['tree'].start, c['tree'].start[1:]):
        if not s['lit']:
            held[a:b], W[a:b, 0], W[a:b, 1:] = True, 1, 0
    return W, held


def lump_shares(c, W, held):
    """A tree in one piece: each thin limb from its fork outwards; a loose picture on it goes as the wood right there."""
    tree = c['tree']
    for k, b in enumerate(c['branches'], 1):
        for f in b['feet']:
            w = smooth(f['far'] / (WOOD_BEND * f['length']))
            W[f['corners'], k], W[f['corners'], 0] = w, 1 - w
            held[f['corners'][w > 0]] = False
    wood = np.isin(tree.face_of, list(c['trunk']))
    surface = Surface(tree.v, tree.t[wood])
    z = tree.v[tree.used, 2]
    foot = z.min() + GROUND_SHARE * np.ptp(z)
    for i, p in enumerate(c['pieces']):
        if i not in c['trunk']:
            if not p['alpha'] and tree.v[tree.ids[i], 2].min() < foot:
                held[tree.ids[i]] = True                # a second stem, or a root
                continue
            d, face, share, _ = surface.query(tree.v[tree.ids[i]])
            q = int(np.argmin(d))
            W[tree.ids[i]] = share[q] @ W[tree.t[wood][face[q]]]
