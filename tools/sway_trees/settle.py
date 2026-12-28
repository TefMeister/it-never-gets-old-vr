"""settle.py -- one movement wherever two pieces of a tree meet (FO-024, FO-097).

Tefa, 2026-12-28: "re-do the tree branches, where it connects so that branches don't shift, just connect and sway".
A tree's branches are pictures that go through each other and through the limbs. Give each its own movement and they slide
past each other at every crossing. So: branches that cross along much of their length share one joint (`together`), and
the shares of all corners are then solved so that at every remaining meeting both surfaces go the same way (`settle`).
"""
import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.sparse import coo_matrix, csr_matrix, diags
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
from scipy.spatial.distance import squareform

from slide import crossings

SAME_PLACE = 1.0        # corners of two pieces this close are one place
ON_SURFACE = 1.5        # a corner this close to a solid face sits on it
WEIGHTS = 4             # what the game's shader takes per corner: three joints and the still one
MEET = 4.0              # how much a meeting weighs against keeping a corner's own share
EVEN = 3.0              # how much a change is spread to the neighbours in the mesh, so nothing gets a kink
CROSSED = 0.25          # two branches that cross over this much of the shorter one's length are one branch
LEAST = 0.004           # smaller shares than this are dropped


class Tree:
    """All shapes of a cut tree as one list of corners and faces, and every place where two pieces meet."""

    def __init__(self, sh, ps, apart=()):
        """apart = pieces that meet nothing: lily pads, the reeds go through the water beside them."""
        self.apart = np.isin(np.arange(len(ps)), list(apart))
        self.sh, self.ps = sh, ps
        self.start = np.cumsum([0] + [len(s['v']) for s in sh])
        self.v = np.concatenate([s['v'] for s in sh])
        self.t = np.concatenate([p['tris'] + self.start[p['shape']] for p in ps])
        self.face_of = np.concatenate([np.full(len(p['tris']), i) for i, p in enumerate(ps)])
        self.ids = [np.unique(p['tris']) + self.start[p['shape']] for p in ps]
        self.piece = np.full(len(self.v), -1)
        for i, x in enumerate(self.ids):
            self.piece[x] = i
        self.used = self.piece >= 0
        e = np.sort(np.concatenate([self.t[:, [0, 1]], self.t[:, [1, 2]], self.t[:, [2, 0]]]), 1)
        self.edges, first = np.unique(e, axis=0, return_index=True)
        self.edge_of = np.tile(self.face_of, 3)[first]
        self.meet()

    def meet(self):
        """Rows (corners a, shares a, corners b, shares b): the two sides of every meeting."""
        v, e = self.v, self.edges
        i, j, w, share = crossings(v[e[:, 0]], v[e[:, 1]], v[self.t], self.edge_of, self.face_of)
        m = ~self.apart[self.edge_of[i]] & ~self.apart[self.face_of[j]]
        i, j, w, share = i[m], j[m], w[m], share[m]
        a = np.concatenate([e[i], e[i][:, :1]], 1)
        wa = np.stack([1 - w, w, np.zeros(len(w))], 1)
        rows = [(a, wa, self.t[j], share)]
        self.pair = np.stack([self.edge_of[i], self.face_of[j]], 1)
        self.at = (v[a] * wa[:, :, None]).sum(1)
        on = np.where(self.used)[0]
        pr = cKDTree(v[on]).query_pairs(SAME_PLACE, output_type='ndarray')
        pr = on[pr]
        pr = pr[(self.piece[pr[:, 0]] != self.piece[pr[:, 1]]) & ~self.apart[self.piece[pr]].any(1)]
        one = np.tile([1.0, 0, 0], (len(pr), 1))
        rows.append((np.repeat(pr[:, :1], 3, 1), one, np.repeat(pr[:, 1:], 3, 1), one))
        self.rows = [np.concatenate(x) for x in zip(*rows)]

    def sits_on(self, ids, faces, reach=ON_SURFACE):
        """Meetings of corners with the faces they lie on."""
        from anchor import Surface
        if not len(ids) or not len(faces):
            return
        d, f, share, _ = Surface(self.v, self.t[faces]).query(self.v[ids])
        m = (d <= reach) & (self.face_of[faces][f] != self.piece[ids])
        if m.any():
            one = np.tile([1.0, 0, 0], (int(m.sum()), 1))
            new = np.repeat(ids[m][:, None], 3, 1), one, self.t[faces][f[m]], share[m]
            self.rows = [np.concatenate(x) for x in zip(self.rows, new)]


def together(tree, of, n, most):
    """Which branches are really one: they cross along much of their length. of = branch per piece (-1 = none).
    At most `most` groups come out. Returns the group of each branch."""
    if n < 2:
        return np.zeros(n, int)
    a, b = of[tree.pair[:, 0]], of[tree.pair[:, 1]]
    m = (a != b) & (a >= 0) & (b >= 0)
    lo, hi = np.minimum(a, b)[m], np.maximum(a, b)[m]
    at = tree.at[m]
    size = np.zeros(n)
    mid = np.zeros((n, 3))
    for k in range(n):
        p = np.concatenate([tree.v[tree.ids[i]] for i in np.where(of == k)[0]])
        size[k], mid[k] = np.linalg.norm(np.ptp(p, 0)), p.mean(0)
    near = np.zeros((n, n))
    order = np.lexsort((hi, lo))
    lo, hi, at = lo[order], hi[order], at[order]
    cuts = np.where(np.diff(lo * n + hi))[0] + 1
    for s in np.split(np.arange(len(lo)), cuts) if len(lo) else []:
        i, j = lo[s[0]], hi[s[0]]
        near[i, j] = near[j, i] = min(1.0, np.linalg.norm(np.ptp(at[s], 0)) / min(size[i], size[j]))
    apart = np.linalg.norm(mid[:, None] - mid[None], axis=2)
    dist = (1 - near) + 0.3 * apart / apart.max()       # crossing decides, being neighbours breaks the tie
    np.fill_diagonal(dist, 0)
    L = linkage(squareform(dist, checks=False), 'average')
    lab = fcluster(L, 1 - CROSSED, 'distance')
    if lab.max() > most:
        lab = fcluster(L, most, 'maxclust')
    return lab - 1


def settle(tree, W0, held, lever):
    """Shares per corner (corners x joints, column 0 = still) as near to W0 as the meetings allow. held = never moves."""
    v = tree.v
    n, K = W0.shape
    # corners at the very same spot are one unknown
    on = np.where(tree.used)[0]
    spot = np.full(n, -1)
    spot[on] = np.unique(np.round(v[on] / 0.05).astype(np.int64), axis=0, return_inverse=True)[1].ravel()
    m = spot.max() + 1
    count = np.bincount(spot[on], minlength=m).astype(float)
    T = np.stack([np.bincount(spot[on], W0[on, k], m) for k in range(1, K)], 1) / count[:, None]
    fix = np.bincount(spot[on], held[on], m) > 0
    T[fix] = 0
    a, wa, b, wb = tree.rows
    c = len(a)
    at = (v[a] * wa[:, :, None]).sum(1)
    cols = np.concatenate([spot[a], spot[b]], 1).ravel()
    row = np.repeat(np.arange(c), 6)
    s = np.concatenate([wa, -wb], 1)
    arm = (v[np.concatenate([a, b], 1)] - at[:, None]) / lever
    parts = [s] + [s * arm[:, :, q] for q in range(3)]
    N = diags(count)
    # a place with a thousand meetings must not outweigh everything else
    busy = np.bincount(cols, np.abs(s).ravel(), m)
    ease = 1 / np.maximum(1.0, (busy[cols].reshape(c, 6) * np.abs(s)).sum(1) / 8)
    for x in parts:
        C = csr_matrix((x.ravel(), (row, cols)), shape=(c, m))
        N = N + MEET * 25 * C.T @ diags(ease) @ C
    e = spot[tree.edges]
    e = np.unique(np.sort(e[e[:, 0] != e[:, 1]], 1), axis=0)
    G = coo_matrix((np.r_[np.ones(len(e)), -np.ones(len(e))], (np.tile(np.arange(len(e)), 2), e.T.ravel())), shape=(len(e), m)).tocsr()
    S = EVEN * G.T @ G
    N = (N + S).tocsc()
    rhs = count[:, None] * T + S @ T
    free = np.where(~fix)[0]
    W = np.zeros((m, K - 1))
    if len(free):
        W[free] = splu(N[free][:, free], permc_spec='MMD_AT_PLUS_A', options=dict(SymmetricMode=True)).solve(rhs[free])
    # three joints a corner at most: keep the largest, solve again with only those
    for _ in range(2):
        W = np.maximum(W, 0)
        keep = np.argsort(np.argsort(-W, 1, 'stable'), 1) < WEIGHTS - 1
        keep &= W > LEAST
        W = np.zeros_like(W)
        for k in range(K - 1):
            u = np.where(keep[:, k] & ~fix)[0]
            if len(u):
                W[u, k] = splu(N[u][:, u], permc_spec='MMD_AT_PLUS_A', options=dict(SymmetricMode=True)).solve(rhs[u, k])
    W = np.where(W > LEAST, W, 0)
    W /= np.maximum(1.0, W.sum(1, keepdims=True))
    out = np.zeros((n, K))
    out[on, 1:] = W[spot[on]]
    out[:, 0] = 1 - out[:, 1:].sum(1)
    out[out < 1e-6] = 0
    return out
