"""slide.py -- where two pieces of a swaying tree pass through each other, how far do they slide past one another? (FO-024)

    python slide.py <originals> <swaying set> [--only part-of-a-name] [--jobs 8]

check_sway.py looks at the corners. A leaf picture is a few big faces and its limb runs through the middle of them, where
there is no corner: this looks at every spot where an edge of one piece goes through a face of another, and compares how
both surfaces move there. Kinds of meeting: with the trunk, with a limb, leaf with leaf. Reads only.
"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.spatial import cKDTree

TIMES = np.linspace(0, 40, 21)
BLOCK = 400000                  # pairs of an edge and a face looked at in one go


def crossings(p0, p1, tri, own_e, own_t):
    """Spots where an edge (p0-p1) goes through a face of another piece: edge, face, place on the edge, shares in the face."""
    lo_t, hi_t = tri.min(1), tri.max(1)
    lo_e, hi_e = np.minimum(p0, p1), np.maximum(p0, p1)
    mid_t, rad_t = (lo_t + hi_t) / 2, np.linalg.norm(hi_t - lo_t, axis=1) / 2
    mid_e, rad_e = (p0 + p1) / 2, np.linalg.norm(p1 - p0, axis=1) / 2
    out = []
    # big and small ones apart, so one long trunk face does not make every search wide
    for a in np.unique(np.ceil(np.log2(rad_t + 1))):
        ft = np.where(np.ceil(np.log2(rad_t + 1)) == a)[0]
        tree = cKDTree(mid_t[ft])
        for c in np.unique(np.ceil(np.log2(rad_e + 1))):
            fe = np.where(np.ceil(np.log2(rad_e + 1)) == c)[0]
            for part in np.array_split(fe, max(1, len(fe) // 4000)):
                near = tree.query_ball_point(mid_e[part], rad_t[ft].max() + rad_e[part].max(), return_sorted=False)
                n = np.array([len(x) for x in near])
                if not n.sum():
                    continue
                e = np.repeat(part, n)
                t = ft[np.concatenate([np.asarray(x, int) for x in near if x])]
                m = (own_e[e] != own_t[t]) & (lo_e[e] <= hi_t[t]).all(1) & (hi_e[e] >= lo_t[t]).all(1)
                e, t = e[m], t[m]
                for i in range(0, len(e), BLOCK):
                    out.append(hit(p0, p1, tri, e[i:i + BLOCK], t[i:i + BLOCK]))
    if not out:
        return np.zeros(0, int), np.zeros(0, int), np.zeros(0), np.zeros((0, 3))
    return tuple(np.concatenate(x) for x in zip(*out))


def hit(p0, p1, tri, e, t):
    d = p1[e] - p0[e]
    a, u, v = tri[t, 0], tri[t, 1] - tri[t, 0], tri[t, 2] - tri[t, 0]
    h = np.cross(d, v)
    det = (u * h).sum(1)
    with np.errstate(divide='ignore', invalid='ignore'):
        s = p0[e] - a
        x = (s * h).sum(1) / det
        q = np.cross(s, u)
        y = (d * q).sum(1) / det
        w = (v * q).sum(1) / det
        ok = (np.abs(det) > 1e-9) & (x >= 0) & (y >= 0) & (x + y <= 1) & (w >= 0) & (w <= 1)
    return e[ok], t[ok], w[ok], np.stack([1 - x[ok] - y[ok], x[ok], y[ok]], 1)


def meetings(sh, ps, trunk, moves):
    """{kind of meeting: how far the two slide past each other at each spot, at the worst moment}, and the spots."""
    start = np.cumsum([0] + [len(s['v']) for s in sh])
    v = np.concatenate([s['v'] for s in sh])
    m = np.concatenate([moves[i] for i in range(len(sh))], 1)
    t = np.concatenate([p['tris'] + start[p['shape']] for p in ps])
    own = np.concatenate([np.full(len(p['tris']), i) for i, p in enumerate(ps)])
    e = np.sort(np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]), 1)
    e, first = np.unique(e, axis=0, return_index=True)
    own_e = np.tile(own, 3)[first]
    i, j, w, share = crossings(v[e[:, 0]], v[e[:, 1]], v[t], own_e, own)
    a = m[:, e[i, 0]] * (1 - w)[None, :, None] + m[:, e[i, 1]] * w[None, :, None]
    b = sum(m[:, t[j, k]] * share[:, k][None, :, None] for k in range(3))
    far = np.linalg.norm(a - b, axis=2).max(0) if len(i) else np.zeros(0)
    kind = np.array([2 if p['alpha'] else 1 for p in ps])
    kind[list(trunk)] = 0
    k = np.minimum(kind[own_e[i]], kind[own[j]])
    at = v[e[i, 0]] * (1 - w)[:, None] + v[e[i, 1]] * w[:, None]
    return {n: far[k == q] for q, n in enumerate(('trunk', 'limb', 'leaf'))}, dict(at=at, far=far, kind=k, a=own_e[i], b=own[j])


def movement(b, B):
    from check_sway import place, read_skin
    out = {}
    for n, y in enumerate(B):
        s = b.blocks[y['index']]
        out[n] = np.zeros((len(TIMES), len(y['v']), 3))
        if s['Skin Instance'] >= 0:
            k = read_skin(b, s)
            on = np.unique(y['t'])
            rest = place(b, s, k, None)[on]
            out[n][:, on] = [place(b, s, k, x)[on] - rest for x in TIMES]
    return out


def tree(job):
    from branches import grow, shapes
    from nifgeo import load
    src, dst = job
    if not os.path.exists(dst):
        return os.path.basename(src), None
    a, b = load(src), load(dst)
    A = shapes(a)
    order = [x['index'] for x in A]
    B = sorted((s for s in shapes(b) if s['name'] != 'NGOFar'), key=lambda s: order.index(s['index']))
    sh, ps, trunk = grow(a)[:3]
    r, _ = meetings(sh, ps, trunk, movement(b, B))
    return os.path.basename(src), {k: (len(x), *(np.percentile(x, [50, 95, 100]) if len(x) else (0, 0, 0))) for k, x in r.items()}


def main():
    a = sys.argv[1:]
    only, jobs = '', 8
    if '--only' in a:
        i = a.index('--only'); only = a[i + 1].lower(); del a[i:i + 2]
    if '--jobs' in a:
        i = a.index('--jobs'); jobs = int(a[i + 1]); del a[i:i + 2]
    src, dst = a
    todo = []
    for d, _, names in os.walk(dst):
        todo += [(os.path.join(src, os.path.relpath(d, dst), n), os.path.join(d, n)) for n in names
                 if n.lower().endswith('.nif') and only in n.lower()]
    todo.sort(key=lambda x: -os.path.getsize(x[0]))         # the big ones first, so none is left over at the end
    print('%-36s %s' % ('slide in units (1.4 cm)', '   '.join('%-5s spots  half   95%%  worst' % k for k in ('trunk', 'limb', 'leaf'))))
    with ProcessPoolExecutor(jobs) as pool:
        for name, r in pool.map(tree, todo):
            print('%-36s %s' % (name, '   '.join('%11d %5.2f %5.2f %6.2f' % r[k] for k in r) if r else 'missing'))


if __name__ == '__main__':
    main()
