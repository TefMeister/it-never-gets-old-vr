"""limbs.py -- the thin limbs of a tree that is one solid lump of wood, no loose branch on it (FO-097).

Tefa, 2026-12-28: "small branches on dead trees should sway a little bit as well". There is nothing to cut in such a model.
So: measure along the wood how far every corner is from the ground, and go from the tips inwards. Where two parts come
together there is a fork; the shorter one is a limb that begins there. A thin limb sways, with a share that is 0 at its
fork and grows outwards, so the wood bends and never opens. Thick ones stand still, only their thin ends move.
"""
import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree

SHORTEST = 35.0         # units (half a metre): anything shorter is a stub
THIN = 0.35             # a limb thinner than this share of the trunk's foot is a small branch
THIN_AT_LEAST = 5.0     # units, half its width
TIP = 0.6               # the end of a thick limb moves from where it is thinner still, or half a crown would go as one
FOOT = 0.03             # the lowest part of the tree, where measuring starts
TOUCHES = 0.8           # units
GROUND_SHARE = 0.08     # a limb that comes down this low stays still


def thickness(v):
    """Half the width of a piece of limb: how far its corners are from its own middle line."""
    if len(v) < 3:
        return 0.0
    x = v - v.mean(0)
    axis = np.linalg.svd(x, full_matrices=False)[2][0]
    return float(np.median(np.linalg.norm(x - np.outer(x @ axis, axis), axis=1)))


def along(d, i, lo, hi):
    return i[(d[i] >= lo) & (d[i] <= hi)]


def forks(d, near):
    """From the tips inwards: [(where it begins, its corners)], every limb with all that grows on it, and the last one."""
    parent = np.full(len(d), -1)
    tip, parts, found = {}, {}, []

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for i in np.argsort(-d, kind='stable'):
        if not np.isfinite(d[i]):
            continue
        parent[i] = i
        tip[i], parts[i] = d[i], [i]
        for j in near.indices[near.indptr[i]:near.indptr[i + 1]]:
            if parent[j] < 0:
                continue
            a, b = root(i), root(j)
            if a == b:
                continue
            if tip[a] < tip[b]:
                a, b = b, a
            if tip[b] - d[i] >= SHORTEST:
                found.append((d[i], np.array(parts[b])))
            parent[b] = a
            parts[a] += parts.pop(b)
    return found, [np.array(p) for p in parts.values()]


def thin_end(v, d, i, thin, found):
    """The part of a thick limb beyond which it is thin all the way: (where that begins, corners), or None.
    What grows on it further down is no part of that, and does not count for how thick it is."""
    whole = np.zeros(len(v), bool)
    whole[i] = True
    side = [(at, j) for at, j in found if len(j) < len(i) and whole[j].all()]
    for _, j in side:
        whole[j] = False
    i = i[whole[i]]
    if len(i) < 5:
        return None
    lo, hi = d[i].min(), d[i].max()
    step = max((hi - lo) / 24, 8.0)
    at = hi
    for x in np.arange(hi - 2 * step, lo, -step):
        ring = along(d, i, x, x + 2 * step)
        if len(ring) >= 5 and thickness(v[ring]) > thin:
            break
        at = x
    else:
        return None                                 # thin down to its beginning: that is not an end
    j = np.unique(np.concatenate([i[d[i] >= at]] + [j for q, j in side if q >= at]))
    return (at, j) if hi - at >= SHORTEST else None


def find(tree, trunk, most):
    """The thin limbs in the wood: one dict per joint, with feet of (corners, how far out each is, pivot, length); and the
    pieces of the trunk that really grow from the ground (a second stem stuck into the first one does not)."""
    ids = np.unique(np.concatenate([tree.ids[i] for i in trunk]))
    faces = tree.t[np.isin(tree.face_of, list(trunk))]
    v, back = np.unique(np.round(tree.v[ids] / 0.05).astype(np.int64), axis=0, return_inverse=True)
    v, back = v * 0.05, back.ravel()
    number = np.full(len(tree.v), -1)
    number[ids] = back
    t = number[faces]
    e = np.unique(np.sort(np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]), 1), axis=0)
    e = e[e[:, 0] != e[:, 1]]
    long = np.linalg.norm(v[e[:, 0]] - v[e[:, 1]], axis=1)
    near = coo_matrix((np.r_[long, long], (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), shape=(len(v),) * 2).tocsr()
    z, tall = v[:, 2], np.ptp(v[:, 2])
    base = np.where(z <= z.min() + FOOT * tall)[0]
    d = dijkstra(near, directed=False, indices=base, min_only=True)
    foot = v[(z <= z.min() + 0.12 * tall) & (z >= z.min() + 0.04 * tall)]
    thin = max(THIN_AT_LEAST, THIN * thickness(foot) if len(foot) > 5 else 0.0)
    grown = {i for i in trunk if np.isfinite(d[number[tree.ids[i]]]).all()}
    # an end that is closed with a mesh the game cannot bend stays still, with all of its limb
    stiff = np.zeros(len(v), bool)
    for i, p in enumerate(tree.ps):
        if not tree.sh[p['shape']]['lit']:
            stiff |= cKDTree(tree.v[tree.ids[i]]).query(v)[0] < TOUCHES
    found, last = forks(d, near)
    limbs, thick = [], [(d[i].min(), i) for i in last if len(i) > 5 and np.isfinite(d[i]).all()]
    for at, i in found:
        size = thickness(v[along(d, i, at, at + max(0.25 * (d[i].max() - at), 12.0))])
        (limbs if size <= thin else thick).append((at, i))
    limbs += [x for x in (thin_end(v, d, i, TIP * thin, found) for _, i in thick) if x]
    # the biggest first; what grows on a limb that already sways goes with it
    limbs.sort(key=lambda x: -len(x[1]))
    taken = np.zeros(len(v), bool)
    feet = []
    low = z.min() + GROUND_SHARE * tall
    for at, i in limbs:
        if taken[i].any() or stiff[i].any() or z[i].min() < low:
            continue
        taken[i] = True
        length = d[i].max() - at
        ring = along(d, i, at, at + max(0.08 * length, 4.0))
        x = v[i]
        feet.append(dict(at=at, on=i, pivot=v[ring if len(ring) else i[np.argmin(d[i])][None]].mean(0), length=float(length),
                         dir=x.mean(0) - v[ring].mean(0) if len(ring) else np.array([0, 0, 1.0])))
    if not feet:
        return [], grown
    lab = np.arange(len(feet))
    if len(feet) > most:                            # neighbours that point the same way share a joint, each with its own foot
        key = np.array([np.r_[f['pivot'], 60 * f['dir'] / (np.linalg.norm(f['dir']) or 1)] for f in feet])
        lab = fcluster(linkage(key, 'ward'), most, 'maxclust')
    out = []
    for k in np.unique(lab):
        g = [f for f, x in zip(feet, lab) if x == k]
        for f in g:
            m = np.isin(back, f['on'])
            f['corners'], f['far'] = ids[m], d[back[m]] - f['at']
        n = np.array([len(f['on']) for f in g], float)
        out.append(dict(members=[], feet=g, pts=np.concatenate([v[f['on']] for f in g]), gap=0.0, rooted=False,
                        pivot=np.average([f['pivot'] for f in g], axis=0, weights=n), reach=max(f['length'] for f in g)))
    return out, grown
