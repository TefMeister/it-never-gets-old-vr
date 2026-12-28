"""branches.py -- cut one still tree model into its branches (FO-024). Reading only: it writes nothing into the game.

A tree model is a trunk piece plus loose pieces (limbs, leaf cards) that only touch each other. This finds the trunk,
hangs every other piece on the limb it grows from, and gives each branch ONE joint, where it leaves the trunk.

    python branches.py <tree.nif> [...] [--joints 17]     print what was found
"""
import sys
from collections import defaultdict

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

from nifgeo import comps, load, tris

SAMPLE_STEP = 12.0      # units between sample points on a face: trunk faces are long and thin
LIMB_REACH = 6.0        # a leaf card this close to a limb hangs on the limb, not on the trunk
MIN_REACH = 20.0        # a piece that stays this close to the trunk (moss, a stub, a patch of bark) stays still
GROUND_SHARE = 0.08     # a piece that starts in the lowest part of the trunk is a root or the ground, and stays still
STAYS = ('knothole', 'decal', 'bark_alpha', 'lilypad')     # pictures laid on the trunk, and leaves lying on water: these never move
LOW_PLANT, STANDS = 300.0, 0.8     # units (4.3 m): lower than this, with a picture that stands on the ground and is this much of its height
LOOSE_BRANCHES = 4      # fewer than this many loose branches: a tree in one piece
ALL_WOOD = 0.9          # so is one with this much of its faces in the trunk
TRUNK_SHARE = 0.12      # a limb that carries more of the crown than this is trunk (a fork, the upper stem)


def rot(b):
    return np.array(b['Rotation'], float).reshape(3, 3)


def shapes(f):
    """Every drawn shape in tree space: index, vertices, triangles, texture, whether it is see-through (leaves),
    and whether it has the shader that joints need (lit)."""
    out = []

    def walk(i, r, t, s):
        b = f.blocks[i]
        if b.fields is None:
            return
        r2, s2 = r @ rot(b), s * b['Scale']
        t2 = t + s * (r @ np.array(b['Translation'], float))
        if b.type in ('NiTriShape', 'NiTriStrips') and b['Data'] >= 0:
            d = f.blocks[b['Data']].fields
            v = np.array(d['Vertices'], float)
            tex, alpha, lit = '', False, False
            for q in b['Properties']:
                p = f.blocks[q]
                if p.type == 'BSShaderPPLightingProperty' and p['Texture Set'] >= 0:
                    tex = f.blocks[p['Texture Set']]['Textures'][0]
                alpha |= p.type == 'NiAlphaProperty'
                lit |= p.type == 'BSShaderPPLightingProperty'
            out.append(dict(index=i, name=b['Name'], v=s2 * v @ r2.T + t2, t=tris(d), tex=tex, alpha=alpha, lit=lit,
                            uv=np.array(d.get('UV Sets') or np.zeros((len(v), 2)), float)))
        for c in b.fields.get('Children', []):
            if c >= 0:
                walk(c, r2, t2, s2)
    walk(f.roots[0], np.eye(3), np.zeros(3), 1.0)
    return out


def sample(v, t, step=SAMPLE_STEP):
    """Points spread over the faces, so a long thin face is not just its three corners."""
    pts = [v[np.unique(t)]]
    a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]
    longest = np.max([np.linalg.norm(a - b, axis=1), np.linalg.norm(b - c, axis=1), np.linalg.norm(c - a, axis=1)], axis=0)
    n = np.clip(np.ceil(longest / step).astype(int), 1, 40)
    for k in np.unique(n):
        if k == 1:
            continue
        m = n == k
        for i in range(k + 1):
            for j in range(k + 1 - i):
                w = np.array([i, j, k - i - j]) / k
                pts.append(a[m] * w[0] + b[m] * w[1] + c[m] * w[2])
    return np.concatenate(pts)


def nearest(tree, pts):
    """tree.query(pts), with points that occur many times asked only once: (distance, index) per point."""
    one, back = np.unique(pts, axis=0, return_inverse=True)
    d, k = tree.query(one)
    return d[back.ravel()], k[back.ravel()]


class Gaps:
    """Distances from one piece to another, each measured once: (nearest, average over the piece)."""

    def __init__(self, ps):
        self.ps, self.trees, self.seen = ps, {}, {}
        self.once = [np.unique(p['pts'], axis=0) for p in ps]
        self.lo = np.array([p['pts'].min(0) for p in ps])
        self.hi = np.array([p['pts'].max(0) for p in ps])

    def tree(self, j):
        if j not in self.trees:
            self.trees[j] = cKDTree(self.ps[j]['pts'])
        return self.trees[j]

    def apart(self, i, j):
        """A quick lower bound: how far apart the two boxes are."""
        return float(np.linalg.norm(np.maximum(0, np.maximum(self.lo[i] - self.hi[j], self.lo[j] - self.hi[i]))))

    def under(self, i, j, limit):
        """The nearest distance if it is under the limit, else infinity: much quicker than get."""
        if (i, j) in self.seen:
            d = self.seen[i, j][0]
            return d if d < limit else np.inf
        return float(self.tree(j).query(self.once[i], distance_upper_bound=limit)[0].min())

    def nearest_of(self, i, js, limit=np.inf):
        """The nearest of several pieces and how far it is, if under the limit: (distance, piece)."""
        best = (limit, None)
        far = {j: self.apart(i, j) for j in js}
        for j in sorted(js, key=far.get):
            if far[j] > best[0] or far[j] >= limit:
                break
            d = self.under(i, j, np.nextafter(best[0], np.inf))
            if d < best[0] or d == best[0] < limit and j < best[1]:
                best = (d, j)
        return best

    def get(self, i, j):
        if (i, j) not in self.seen:
            d = nearest(self.tree(j), self.ps[i]['pts'])[0]
            self.seen[i, j] = (float(d.min()), float(d.mean()))
        return self.seen[i, j]


def islands(n, t):
    """Faces that share a vertex number (not just a place): the model's own seams."""
    e = np.concatenate([t[:, [0, 1]], t[:, [1, 2]]])
    return connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(n, n)), directed=False)[1]


def pieces(sh):
    out = []
    for si, s in enumerate(sh):
        _, lab = comps(s['v'], s['t'], 0.05)
        if s['alpha']:                          # a crown whose cards only touch at their corners: cut it at the seams
            tl, seams = lab[s['t'][:, 0]], islands(len(s['v']), s['t'])
            for k in np.unique(tl):
                if np.sum(tl == k) > TRUNK_SHARE * sum(len(x['t']) for x in sh):
                    lab = np.where(lab == k, lab.max() + 1 + seams, lab)
        tl = lab[s['t'][:, 0]]
        for k in np.unique(tl):
            t = s['t'][tl == k]
            out.append(dict(shape=si, verts=np.where(lab == k)[0], tris=t, alpha=s['alpha'], pts=sample(s['v'], t)))
    return out


def find_trunk(ps, sh):
    """The tall solid piece that reaches lowest. Leaf-only textures never win while a solid piece exists."""
    def looks_bark(p):
        return any(w in sh[p['shape']]['tex'].lower() for w in ('bark', 'hard', 'trunk', 'wood'))
    pool = [i for i, p in enumerate(ps) if looks_bark(p)] or [i for i, p in enumerate(ps) if not p['alpha']] or range(len(ps))
    lo = min(ps[i]['pts'][:, 2].min() for i in pool)
    return max(pool, key=lambda i: np.ptp(ps[i]['pts'][:, 2]) - 0.5 * (ps[i]['pts'][:, 2].min() - lo))


JOINTS_PER_DRAW = 18            # what the game's joint shaders hold (54 registers, 3 per joint); one of them is the still one


def cut(f, max_joints=JOINTS_PER_DRAW - 1):
    """Cut the tree into branches. Branches that cross along their length become one; with 17 joints a mesh is one draw."""
    from settle import Tree, together
    sh, ps, trunk, owner, trunk_pts = grow(f)
    c = planted(sh, ps) if from_the_ground(sh, ps) else joints(sh, ps, trunk, owner, trunk_pts)
    c['grown'] = sh, ps, set(trunk), owner, trunk_pts
    c['tree'] = Tree(sh, ps, {i for i, p in enumerate(ps) if on_water(sh, p) or not sh[p['shape']]['lit']})
    c['lump'] = not c['planted'] and one_lump(ps, trunk, c['branches'])
    if c['lump']:                               # nothing to cut: the thin limbs are found inside the wood
        import limbs
        c['branches'], c['trunk'] = limbs.find(c['tree'], trunk, max_joints)
        c['still'] = []
        for b in c['branches']:
            finish(b)
        return c
    of = np.full(len(c['pieces']), -1)
    for k, b in enumerate(c['branches']):
        of[b['members']] = k
    lab = together(c['tree'], of, len(c['branches']), max_joints)
    c['branches'] = sorted((merge([b for b, x in zip(c['branches'], lab) if x == k]) for k in np.unique(lab)),
                           key=lambda b: b['pivot'][2])
    return c


def on_water(sh, p):
    return 'lilypad' in sh[p['shape']]['tex'].lower()


def one_lump(ps, trunk, branches):
    """Bare wood in one piece: hardly a loose branch on it, or hardly any of the wood is loose."""
    wood = sum(len(ps[i]['tris']) for i in trunk) / sum(len(p['tris']) for p in ps)
    return (len(branches) < LOOSE_BRANCHES or wood > ALL_WOOD) and not any(ps[i]['alpha'] for i in trunk)


def from_the_ground(sh, ps):
    """A clump of reeds or a low bush: only pictures, standing on the ground. It has no trunk to hold on to."""
    if any(not p['alpha'] for p in ps) or any('canopy' in s['tex'].lower() for s in sh):
        return False
    low, high = (np.array([f(p['pts'][:, 2]) for p in ps if not on_water(sh, p)]) for f in (np.min, np.max))
    tall = high.max() - low.min()
    return tall < LOW_PLANT and bool(((high - low) > STANDS * tall).any())


def planted(sh, ps):
    """Every picture sways about the ground right under it; what lies on the water stays still."""
    ground = min(p['pts'][:, 2].min() for p in ps)
    br, still = [], []
    for i, p in enumerate(ps):
        z, x = p['pts'][:, 2], p['pts']
        foot = np.r_[x[z <= z.min() + 0.05 * np.ptp(z) + 0.01].mean(0)[:2], ground]
        b = dict(members=[i], pivot=foot, pts=x, gap=0.0, rooted=on_water(sh, p), reach=float(np.ptp(z)))
        finish(b)
        b['feet'] = [dict(members=[i], pivot=foot, length=float(z.max() - ground))]
        (still if b['rooted'] else br).append(b)
    return dict(shapes=sh, pieces=ps, trunk=set(), branches=br, still=still, planted=True)


def merge(g):
    """Several branches on one joint; each still begins at its own place on the trunk."""
    w = np.array([len(b['pts']) for b in g], float)
    m = dict(members=sum((b['members'] for b in g), []), pts=np.concatenate([b['pts'] for b in g]),
             reach=max(b['reach'] for b in g), gap=max(b['gap'] for b in g), rooted=False,
             pivot=np.average([b['pivot'] for b in g], axis=0, weights=w), feet=sum((b['feet'] for b in g), []))
    finish(m)
    return m


def grow(f):
    """Trunk and branches; while one limb carries a big part of the crown, call that limb trunk and look again."""
    sh = shapes(f)
    ps = pieces(sh)
    trunk = {find_trunk(ps, sh)}
    gaps = Gaps(ps)
    total = sum(len(p['tris']) for i, p in enumerate(ps) if i not in trunk) or 1
    while True:
        owner, limbs, trunk_pts = hang(sh, ps, trunk, gaps)
        load_of = defaultdict(int)
        for i, o in owner.items():
            load_of[o] += len(ps[i]['tris'])
        thick = [o for o in limbs if owner[o] == o and load_of[o] - len(ps[o]['tris']) > TRUNK_SHARE * total]
        if not thick or len(trunk) > 40:
            return sh, ps, trunk, owner, trunk_pts
        trunk |= set(thick)


def hang(sh, ps, trunk, gaps):
    """Which branch every loose piece belongs to: {piece: the piece that leads its branch}."""
    bark = {sh[ps[i]['shape']]['tex'].lower() for i in trunk}
    trunk_pts = np.concatenate([ps[i]['pts'] for i in trunk])
    trunk_gap = {i: gaps.nearest_of(i, sorted(trunk))[0] for i in range(len(ps)) if i not in trunk}
    limbs = [i for i, p in enumerate(ps) if i not in trunk
             and ('bark' in sh[p['shape']]['tex'].lower() or sh[p['shape']]['tex'].lower() in bark)]
    owner = {i: i for i in limbs}
    # a limb that never comes near the trunk grows from another limb
    gap = {i: trunk_gap[i] for i in limbs}
    for i in sorted(limbs, key=lambda i: gap[i]):
        if gap[i] > LIMB_REACH:
            d, j = gaps.nearest_of(i, [j for j in limbs if j != i and gap[j] < gap[i]], gap[i])
            if d < gap[i]:
                owner[i] = owner[j]
    # leaf cards: on the limb they follow best; else grown outwards from the trunk card by card, each on its nearest
    # neighbour that already has a branch (a card floating far out moves with the cards that carry it)
    loose = []
    for i in range(len(ps)):
        if i in trunk or i in owner:
            continue
        best = None
        for j in limbs:
            if gaps.apart(i, j) >= LIMB_REACH or gaps.under(i, j, LIMB_REACH) == np.inf:
                continue
            mean = gaps.get(i, j)[1]
            if best is None or mean < best[0]:
                best = (mean, j)
        if best:
            owner[i] = owner[best[1]]
        else:
            loose.append(i)
    dist = {i: (max(trunk_gap[i] - LIMB_REACH, 0.0), i) for i in loose}

    def offer(j):
        some = np.fromiter(dist, int, len(dist))
        box = np.maximum(0, np.maximum(gaps.lo[some] - gaps.hi[j], gaps.lo[j] - gaps.hi[some]))
        for i in some[np.linalg.norm(box, axis=1) < np.array([dist[k][0] for k in some])].tolist():
            d = gaps.under(i, j, dist[i][0])
            if d < dist[i][0]:
                dist[i] = (d, owner[j])
    for j in list(owner):
        offer(j)
    while dist:
        i = min(dist, key=lambda k: dist[k][0])
        owner[i] = dist.pop(i)[1]
        offer(i)
    return owner, limbs, trunk_pts


def to_trunk(ps, trunk, trunk_pts):
    tree = cKDTree(trunk_pts)
    return {i: nearest(tree, p['pts']) for i, p in enumerate(ps) if i not in trunk}


def joints(sh, ps, trunk, owner, trunk_pts):
    """One joint per branch, where it leaves the trunk; what hugs the trunk or the ground stays still."""
    far = to_trunk(ps, trunk, trunk_pts)
    ground = trunk_pts[:, 2].min() + GROUND_SHARE * np.ptp(np.concatenate([p['pts'][:, 2] for p in ps]))
    groups = defaultdict(list)
    for i, o in owner.items():
        if not any(w in sh[ps[i]['shape']]['tex'].lower() for w in STAYS):
            groups[o].append(i)
    # a limb that reaches the ground is a root or a prop: it and all it carries stay still
    low = min(p['pts'][:, 2].min() for p in ps)
    foot = low + GROUND_SHARE * (max(p['pts'][:, 2].max() for p in ps) - low)
    rooted = {o for o, members in groups.items() if any(not ps[m]['alpha'] and ps[m]['pts'][:, 2].min() < foot for m in members)}
    # the joint: where the branch comes nearest to the trunk
    br = []
    for o, members in groups.items():
        lead = ps[o]['pts']
        d, k = far[o]
        near = d <= d.min() + 4.0
        pivot = trunk_pts[k[near]].mean(0) * 0.5 + lead[near].mean(0) * 0.5
        pts = np.concatenate([ps[m]['pts'] for m in members])
        br.append(dict(members=members, pivot=pivot, pts=pts, gap=float(d.min()), rooted=o in rooted,
                       reach=float(np.percentile(np.concatenate([far[m][0] for m in members]), 95))))
    for b in br:
        finish(b)
        b['feet'] = [dict(members=b['members'], pivot=b['pivot'], length=b['length'])]
    moves = [b['reach'] >= MIN_REACH and b['pivot'][2] > ground and not b['rooted'] for b in br]
    still = [b for b, m in zip(br, moves) if not m]
    br = [b for b, m in zip(br, moves) if m]
    return dict(shapes=sh, pieces=ps, trunk=trunk, branches=br, still=still, planted=False)


def finish(b):
    rel = b['pts'] - b['pivot']
    dist = np.linalg.norm(rel, axis=1)
    b['length'] = float(np.percentile(dist, 97))
    d = rel[dist > 0.5 * dist.max()].mean(0)
    b['dir'] = d / (np.linalg.norm(d) or 1.0)


def main():
    args = sys.argv[1:]
    cap = JOINTS_PER_DRAW - 1
    if '--joints' in args:
        i = args.index('--joints'); cap = int(args[i + 1]); del args[i:i + 2]
    for p in args:
        c = cut(load(p), cap)
        L = np.array([b['length'] for b in c['branches']] or [0])
        tz = np.concatenate([c['pieces'][i]['pts'][:, 2] for i in c['trunk']])
        print('%-34s pieces %3d  trunk of %2d z %.0f..%.0f  branches %2d  still %2d  length %.0f/%.0f/%.0f  worst gap %.1f' % (
            p.replace('\\', '/').split('/')[-1], len(c['pieces']), len(c['trunk']), tz.min(), tz.max(),
            len(c['branches']), len(c['still']), L.min(), np.median(L), L.max(), max([b['gap'] for b in c['branches']] or [0])))


if __name__ == '__main__':
    main()
