"""check_sway.py -- read a finished swaying tree back with separate code and prove it.

    python check_sway.py <original.nif> <swaying.nif> [...pairs]

Asks: with every joint at rest, is each vertex where it was? Is every face still there, drawn once? Does anything move
more than it may? Do the loops close? Do the trunk's vertices never move? Is everything else in the file unchanged?
And Tefa's rule of 2026-12-28, "the cut off point where the joint is, that spot must always stay anchored": does
whatever touches the trunk stand still, and do pieces that touch each other never slide apart?
"""
import struct
import sys

import numpy as np
from scipy.spatial import cKDTree

from branches import from_the_ground, grow, joints, on_water, one_lump, sample, shapes
from nifgeo import load, tris
from slide import meetings

GROUND_SHARE = 0.08         # the foot of the tree: nothing solid down here may move (a drooping bough of needles may)
FOOT_WIDE = 40.0            # units from the middle: this close to the trunk needles hardly may; on a low bush 15 % of its height
NEEDLE_MAY = 0.6            # units (0.9 cm): what leaves at the very foot may move
MAX_TRAVEL = 12.0           # units (17 cm): more than this is not "a little bit"
TOUCHES = 0.8               # units: closer than this to the trunk, or to another piece, is touching it
STRETCH_MAY = 0.3           # units (4 mm): an edge of solid wood may get this much longer or shorter,
STRETCH_SHARE = 0.015       # or this much of its own length
FOOT_MAY = 0.05             # units (0.7 mm): what touches the trunk may move this much
SLIDE_MAY = 0.2             # units (3 mm): 19 of 20 spots where pieces go through each other slide less than this
SLIDE_WORST = 0.6           # units (9 mm): and no spot more


def read_skin(f, shape):
    d, p, root, n = struct.unpack_from('<iiiI', f.blocks[shape['Skin Instance']].raw)
    bones = struct.unpack_from('<%di' % n, f.blocks[shape['Skin Instance']].raw, 16)
    raw = f.blocks[d].raw
    off = 52
    nb, has = struct.unpack_from('<IB', raw, off); off += 5
    assert nb == n and has == 1
    data = []
    for _ in range(nb):
        x = struct.unpack_from('<9f3ff3ffH', raw, off); off += 70
        w = np.frombuffer(raw, dtype=[('i', '<u2'), ('w', '<f4')], count=x[17], offset=off); off += 6 * x[17]
        data.append((np.array(x[:9]).reshape(3, 3), np.array(x[9:12]), x[12], np.array(x[13:16]), x[16], w))
    assert off == len(raw)
    raw = f.blocks[p].raw
    off = 4
    faces, per_draw = [], []
    vb = [{} for _ in range(nb)]                    # per joint: vertex -> share, as the draws have it
    for _ in range(struct.unpack_from('<I', raw)[0]):
        nv, nt, k, ns, nw = struct.unpack_from('<5H', raw, off); off += 10
        assert ns == 0 and nw == 4
        pb = struct.unpack_from('<%dH' % k, raw, off); off += 2 * k + 1
        vm = np.frombuffer(raw, '<u2', nv, off); off += 2 * nv + 1
        wt = np.frombuffer(raw, '<f4', nv * 4, off).reshape(-1, 4); off += 16 * nv + 1
        t = np.frombuffer(raw, '<u2', nt * 3, off).reshape(-1, 3); off += 6 * nt + 1
        ix = np.frombuffer(raw, 'u1', nv * 4, off).reshape(-1, 4); off += 4 * nv
        assert np.allclose(wt.sum(1), 1) and ix.max() < k and t.max() < nv
        assert (wt >= 0).all()
        for a, bs, ws in zip(vm.tolist(), ix.tolist(), wt.tolist()):
            for b, w in zip(bs, ws):
                assert w == 0 or vb[pb[b]].setdefault(a, w) == w
        faces.append(vm[t]); per_draw.append(k)
    assert off == len(raw)
    for b, x in enumerate(data):                    # both lists of the file agree on which joint holds which vertex
        assert dict(zip(x[5]['i'].tolist(), x[5]['w'].tolist())) == vb[b]
    return root, bones, data, np.concatenate(faces), per_draw


def pose(f, node, t):
    b = f.blocks[node]
    tr = np.array(b['Translation'])
    if b['Controller'] < 0:
        return np.eye(3), tr
    c = f.blocks[b['Controller']]
    ip = f.blocks[c['Interpolator']]
    keys = f.blocks[ip['Data']]['Rotations']['keys']
    tt = np.array([k['time'] for k in keys]); q = np.array([k['value'] for k in keys])
    assert c['Target'] == node and np.all(np.diff(tt) > 0) and tt[0] == 0 and tt[-1] == c['Stop Time']
    assert np.allclose(q[0], q[-1]) and np.allclose(ip['Translation'], tr)
    if t is None:
        return np.eye(3), tr
    w, x, y, z = (lambda v: v / np.linalg.norm(v))(np.array([np.interp(t % tt[-1], tt, q[:, i]) for i in range(4)]))
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)],
                     [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)],
                     [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)]]), tr


def place(f, shape, skin, t):
    """Where the game puts the vertices of this mesh at time t (None = every joint at rest)."""
    v = np.array(f.blocks[shape['Data']]['Vertices'], float)
    out, share = np.zeros(v.shape), np.zeros(len(v))
    _, bones, data, *_ = skin
    for node, (r, tr, s, mid, rad, w) in zip(bones, data):
        R, T = pose(f, node, t)
        ids = w['i']
        local = s * v[ids] @ r.T + tr
        assert np.linalg.norm(local - mid, axis=1).max() <= rad * 1.001 + 0.05
        out[ids] += w['w'][:, None] * (local @ R.T + T)
        share[ids] += w['w']
    assert np.all((share == 0) | (np.abs(share - 1) < 1e-5))
    out[share == 0] = np.nan
    return out + np.array(f.blocks[f.roots[0]]['Translation'])


def same_faces(a, b):
    def key(t):
        k = np.argmin(t, 1)
        r = np.stack([t[np.arange(len(t)), (k + i) % 3] for i in range(3)], 1)
        return r[np.lexsort(r.T)]
    return len(a) == len(b) and np.array_equal(key(np.asarray(a, int)), key(np.asarray(b, int)))


def check_twins(a, b, A, B, twins):
    """Beside every mesh with joints its original, hidden, exactly as it was. Returns the parents that got one more child."""
    more = {}
    moving = [s['index'] for s in B if b.blocks[s['index']]['Skin Instance'] >= 0]
    assert len(twins) == len(moving)
    up = {c: i for i, x in enumerate(b.blocks) if x.fields for c in x.fields.get('Children', []) if c >= 0}
    was = {s['index']: s for s in A}
    for near, t in zip(moving, twins):
        o, n, w = a.blocks[near], b.blocks[near], b.blocks[t['index']]
        assert n['Name'] == 'NGONear' and not n['Flags'] & 1 and w['Name'] == 'NGOFar' and w['Flags'] == o['Flags'] | 1
        assert w.type == o.type and up[near] == up[t['index']]
        assert {k for k in o.fields if o.fields[k] != w.fields[k]} <= {'Name', 'Flags', 'Data'}
        d, e = a.blocks[o['Data']], b.blocks[w['Data']]
        assert w['Data'] != n['Data'] and d.type == e.type and all(d.fields[k] == e.fields[k] for k in d.fields)
        assert np.array_equal(was[near]['v'], t['v']) and np.array_equal(was[near]['t'], t['t'])
        assert not any(b.blocks[q]['Shader Flags'] & 2 for q in w['Properties'] if b.blocks[q].type == 'BSShaderPPLightingProperty')
        more.setdefault(up[near], []).append(t['index'])
    return more


def anchored(grown, moves):
    """The furthest that anything touching the trunk (or, without one, the ground) moves, and how far pieces that go
    through each other slide past one another, at corners and in the middle of faces: 95 % of the spots, and the worst."""
    sh, ps, trunk, owner, trunk_pts = grown
    ps = [p for p in ps if not on_water(sh, p)]         # the trunk is never one of those
    v, m = [], []
    for p in ps:
        ids = np.unique(p['tris'])
        v.append(sh[p['shape']]['v'][ids]); m.append(moves[p['shape']][:, ids])
    low = min(x[:, 2].min() for x in v)
    if from_the_ground(sh, ps):
        on = np.concatenate([x[:, 2] < low + TOUCHES for x in v])
        trunk = set()
    elif one_lump(ps, trunk, joints(sh, ps, trunk, owner, trunk_pts)['branches']):
        on = np.concatenate([x[:, 2] < low + GROUND_SHARE * np.ptp(trunk_pts[:, 2]) for x in v])
        for i in trunk:                                 # the wood bends: no edge of it gets longer or shorter to speak of
            t, x, y = ps[i]['tris'], sh[ps[i]['shape']]['v'], moves[ps[i]['shape']]
            e = np.unique(np.sort(np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]), 1), axis=0)
            was = np.linalg.norm(x[e[:, 0]] - x[e[:, 1]], axis=1)
            now = np.linalg.norm(x[e[:, 0]] + y[:, e[:, 0]] - x[e[:, 1]] - y[:, e[:, 1]], axis=2)
            over = (np.abs(now - was).max(0) - np.maximum(STRETCH_MAY, STRETCH_SHARE * was)).max()
            assert over < 0, 'the wood stretches %.2f units more than it may' % over
    else:
        bark = cKDTree(np.concatenate([sample(sh[ps[i]['shape']]['v'], ps[i]['tris'], 1.2) for i in trunk]))
        on = bark.query(np.concatenate(v), distance_upper_bound=TOUCHES)[0] < TOUCHES
    foot = np.linalg.norm(np.concatenate(m, 1)[:, on], axis=2).max(initial=0)
    far = np.concatenate(list(meetings(sh, ps, trunk, moves)[0].values()))
    return foot, *(np.percentile(far, [95, 100]) if len(far) else (0.0, 0.0))


def check(src, dst, grown=None):
    """grown = what branches.grow says about the original, when it was just asked: it takes half of the time."""
    a, b = load(src), load(dst)
    A, B = shapes(a), shapes(b)
    twins = [s for s in B if s['name'] == 'NGOFar']
    B = [s for s in B if s['name'] != 'NGOFar']
    B.sort(key=lambda s: [x['index'] for x in A].index(s['index']))
    assert [s['index'] for s in A] == [s['index'] for s in B]
    more = check_twins(a, b, A, B, twins)
    worst_rest = travel = 0.0
    draws = still = moving = 0
    joints = set()
    times = np.linspace(0, 40, 21)
    moves = {}
    allz = np.concatenate([x['v'][np.unique(x['t'])][:, 2] for x in A])
    foot = allz.min() + GROUND_SHARE * (allz.max() - allz.min())
    for x, y in zip(A, B):
        s = b.blocks[y['index']]
        assert same_faces(x['t'], y['t'])
        moves[len(moves)] = np.zeros((len(times), len(x['v']), 3))
        if s['Skin Instance'] < 0:
            draws += 1
            still += len(np.unique(x['t']))
            continue
        k = read_skin(b, s)
        assert k[0] == b.roots[0] and max(k[4]) <= 18 and same_faces(x['t'], k[3])
        on = np.unique(x['t'])
        rest = place(b, s, k, None)[on]
        worst_rest = max(worst_rest, np.abs(rest - x['v'][on]).max())
        moves[len(moves) - 1][:, on] = [place(b, s, k, t)[on] - rest for t in times]
        far = np.linalg.norm(moves[len(moves) - 1][:, on], axis=2).max(0)
        travel = max(travel, far.max())
        at = x['v'][on]
        low = at[:, 2] < foot
        if x['alpha']:
            low &= np.hypot(at[:, 0], at[:, 1]) < min(FOOT_WIDE, 0.15 * np.ptp(allz))
        assert far[low].max(initial=0) < (NEEDLE_MAY if x['alpha'] else 1e-3), 'the foot of the tree moves'
        still += int((far < 1e-3).sum()); moving += int((far >= 1e-3).sum())
        draws += len(k[4]); joints |= {n for n in k[1] if b.blocks[n]['Controller'] >= 0}
        flags = [b.blocks[q]['Shader Flags'] for q in s['Properties'] if b.blocks[q].type == 'BSShaderPPLightingProperty']
        assert flags and all(q & 2 for q in flags)
    assert all(b.blocks[n]['Flags'] & 1 for n in joints)
    assert worst_rest < 0.05, worst_rest
    assert 0.5 < travel < MAX_TRAVEL, travel
    foot_moves, slide, slide_worst = anchored(grown or grow(a), moves)
    assert foot_moves < FOOT_MAY, 'a branch moves where it touches the trunk: %.2f units' % foot_moves
    assert slide < SLIDE_MAY and slide_worst < SLIDE_WORST, 'pieces slide past each other: %.2f, worst %.2f units' % (slide, slide_worst)
    assert next(x for x in b.blocks if x.type == 'BSXFlags')['Integer Data'] & 1
    # everything not about the sway is byte for byte what it was
    for i, (p, q) in enumerate(zip(a.blocks, b.blocks)):
        if p.fields is None:
            assert p.raw == q.raw and p.type == q.type
        elif p.type not in ('BSXFlags', 'NiTriStripsData', 'NiTriStrips', 'NiTriShape') and i != a.roots[0]:
            d = {k for k in p.fields if p.fields[k] != q.fields.get(k)}
            if i in more:
                assert d == {'Num Children', 'Children'} and list(q['Children']) == list(p['Children']) + more[i]
                continue
            assert d <= {'Shader Flags'}, (i, p.type, d)
    p, q = a.blocks[a.roots[0]], b.blocks[b.roots[0]]
    own_flag = not any(x.type == 'BSXFlags' for x in a.blocks)      # a bush without the flag block got one
    may = {'Name', 'Num Children', 'Children'} | ({'Num Extra Data List', 'Extra Data List'} if own_flag else set())
    assert p.type == q.type and {k for k in p.fields if p.fields[k] != q.fields[k]} == may
    assert list(q['Extra Data List'])[:len(p['Extra Data List'])] == list(p['Extra Data List'])
    assert len(q['Extra Data List']) == len(p['Extra Data List']) + own_flag
    assert q['Name'] == 'NGOSwayTree' and list(q['Children'])[:len(p['Children'])] == list(p['Children'])
    after = list(q['Children'])[len(p['Children']):]
    twin_here = more.get(b.roots[0], [])
    assert after[:-1] == twin_here
    group = b.blocks[after[-1]]
    assert group['Name'] == 'SwayJoints' and group['Flags'] & 1 and group['Scale'] == 1 and not any(group['Translation'])
    assert np.array_equal(np.reshape(group['Rotation'], (3, 3)), np.eye(3)) and joints <= set(group['Children'])
    assert a.blocks[a.roots[0]]['Collision Object'] == b.blocks[b.roots[0]]['Collision Object']
    return ('OK  %-34s joints %2d  draws %d (was %d)  rest error %.4f  furthest tip %.1f units = %.1f cm  foot %.3f  slide %.2f worst %.2f  vertices moving %d, still %d' % (
        dst.replace('\\', '/').split('/')[-1], len(joints), draws, len(A), worst_rest, travel, travel * 1.42875, foot_moves, slide, slide_worst, moving, still))


if __name__ == '__main__':
    for i in range(1, len(sys.argv) - 1, 2):
        print(check(sys.argv[i], sys.argv[i + 1]))
