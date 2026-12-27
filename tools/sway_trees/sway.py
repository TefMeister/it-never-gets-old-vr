"""sway.py -- give one still tree model joints and a small, uneven sway (FO-024).

    python sway.py <in.nif> <out.nif> [--joints 17] [--strength 1.0]

What it makes: the same tree (every vertex, picture, colour and the collision untouched), plus one joint per branch.
Each branch has its own angle, reach, direction and loop length, so the tree never moves as one. The leaves stay ONE
mesh moved by joints (like the game's own NCR flag), so a tree does not turn into dozens of objects to draw.
Beside every mesh with joints stands its untouched original, hidden: our add-on shows that one while the tree is far
away or out of view, because a mesh with joints costs far more to draw, also when it stands still.
"""
import struct
import sys
import zlib

import numpy as np

from branches import JOINTS_PER_DRAW, cut
from nifgeo import load, tris

WEIGHTS = 4                     # per vertex, as in every joint-moved model of the game
SKINNED = 0x2                   # shader flag
ROOT_NAME = 'NGOSwayTree'       # how our add-on (sway-trees/) knows one of ours
NEAR_NAME, FAR_NAME = 'NGONear', 'NGOFar'       # the mesh with joints, and its still original beside it
GROUP_NAME = 'SwayJoints'       # all joints hang on this one node, and it is hidden: nothing on them to draw, so the game
JOINT_FLAGS = 0x8000E | 0x1     # skips a tree's 50 joints at one look (387 trees at Point Lookout = 20,000 looks a picture)
HIDDEN = 0x1                    # object flag: without our add-on the original stays hidden, the tree is drawn once
ANIMATED = 0x1                  # BSXFlags: without it the game never moves the model
LOOPING = 0x48                  # controller: active, looping (as dlc05holorobotactivate)
TIP_TRAVEL = (1.6, 4.2)         # how far a branch tip wanders from rest, game units (1 unit = 1.4 cm): 2 to 6 cm
MAX_ANGLE = np.radians(2.2)
LOOP = (6.5, 13.0)              # seconds; every branch its own
KEYS = 24
FAR = 3.4028234663852886e38


def quat(rv):
    a = np.linalg.norm(rv)
    if a < 1e-12:
        return (1.0, 0.0, 0.0, 0.0)
    return (float(np.cos(a / 2)),) + tuple(float(x) for x in rv / a * np.sin(a / 2))


def motion(b, rng, strength):
    """A branch's own little path: a slow bend one way, a smaller faster one across it. Returns (loop, times, rotvecs)."""
    d = b['dir']
    across = np.cross(d, [0, 0, 1.0])
    across = across / np.linalg.norm(across) if np.linalg.norm(across) > 0.2 else np.cross(d, [1.0, 0, 0])
    across /= np.linalg.norm(across)
    up = np.cross(across, d)
    tilt = rng.uniform(0, np.pi)                            # which way this branch likes to go
    a1 = np.cos(tilt) * across + np.sin(tilt) * up
    a2 = -np.sin(tilt) * across + np.cos(tilt) * up
    angle = min(rng.uniform(*TIP_TRAVEL) / max(b['length'], 1.0), MAX_ANGLE) * strength
    loop = float(np.float32(rng.uniform(*LOOP)))
    t = np.linspace(0, 1, KEYS + 1)
    p = rng.uniform(0, 2 * np.pi, 5)
    w = 2 * np.pi * t
    s1 = np.sin(w + p[0]) + 0.45 * np.sin(2 * w + p[1]) + 0.22 * np.sin(3 * w + p[2])
    s2 = 0.5 * np.sin(w + p[3]) + 0.3 * np.sin(2 * w + p[4])
    rv = np.outer(s1, a1) + np.outer(s2, a2)
    return loop, t * loop, rv * (angle / np.linalg.norm(rv, axis=1).max())


def partition(tri, bone_of, order):
    """One draw per at most JOINTS_PER_DRAW joints. Returns the NiSkinPartition bytes and the number of draws."""
    tb = bone_of[tri[:, 0]]
    used = [b for b in order if np.any(tb == b)]
    groups = [used[i:i + JOINTS_PER_DRAW] for i in range(0, len(used), JOINTS_PER_DRAW)]
    out = [struct.pack('<I', len(groups))]
    for g in groups:
        t = tri[np.isin(tb, g)]
        vmap, inv = np.unique(t, return_inverse=True)
        t = inv.reshape(-1, 3)
        local = {b: i for i, b in enumerate(g)}
        idx = np.zeros((len(vmap), WEIGHTS), np.uint8)
        idx[:, 0] = [local[b] for b in bone_of[vmap]]
        wt = np.zeros((len(vmap), WEIGHTS), np.float32)
        wt[:, 0] = 1.0
        out += [struct.pack('<5H', len(vmap), len(t), len(g), 0, WEIGHTS), struct.pack('<%dH' % len(g), *g),
                b'\1', vmap.astype('<u2').tobytes(), b'\1', wt.astype('<f4').tobytes(),
                b'\1', t.astype('<u2').tobytes(), b'\1', idx.tobytes()]
    return b''.join(out), len(groups)


def transform_bytes(r, t, s):
    return struct.pack('<9f3ff', *np.asarray(r, float).ravel(), *t, s)


def sway(f, joints=17, strength=1.0, seed=0, max_draws=None):
    """Change the read model `f` in place. Returns a report."""
    from fnv_mcp.assets.nif.file import Block
    c = cut(f, joints, max_draws)
    if not c['branches']:
        return dict(branches=0)
    rng = np.random.default_rng(seed)
    root = f.roots[0]
    assert np.allclose(np.array(f.blocks[root]['Rotation']).reshape(3, 3), np.eye(3)) and f.blocks[root]['Scale'] == 1.0
    base = np.array(f.blocks[root]['Translation'], float)
    bone_of = [np.zeros(len(s['v']), int) for s in c['shapes']]
    for k, b in enumerate(c['branches'], 1):
        for m in b['members']:
            p = c['pieces'][m]
            bone_of[p['shape']][p['verts']] = k
    # the joints: number 0 holds everything that stays still
    nodes = [f.add('NiNode', Name='SwayStill', Flags=JOINT_FLAGS)]
    table = []
    for k, b in enumerate(c['branches'], 1):
        loop, times, rv = motion(b, rng, strength)
        q = [quat(x) for x in rv]
        q[-1] = q[0]                                        # the loop closes exactly
        pivot = tuple(float(np.float32(x)) for x in b['pivot'] - base)
        node = f.add('NiNode', Name='Sway%02d' % k, Flags=JOINT_FLAGS, Translation=pivot)
        data = f.add('NiTransformData', Rotations={'type': 1, 'xyz': None, 'keys': [
            {'time': float(np.float32(t)), 'value': v} for t, v in zip(times, q)]})
        ip = f.add('NiTransformInterpolator', Translation=pivot, Rotation=q[0], Scale=1.0, Data=data)
        f.blocks[node]['Controller'] = f.add('NiTransformController', Flags=LOOPING, Target=node, Interpolator=ip,
                                             **{'Start Time': 0.0, 'Stop Time': loop})
        nodes.append(node)
        table.append(dict(pivot=[float(x) for x in b['pivot']], length=b['length'], loop=loop,
                          angle=float(np.degrees(np.linalg.norm(rv, axis=1).max())), times=times.tolist(),
                          rotvec=rv.tolist()))
    f.blocks[root]['Name'] = ROOT_NAME
    draws = before = 0
    for si, s in enumerate(c['shapes']):
        before += 1
        used = np.unique(bone_of[si][np.unique(s['t'])])
        if len(used) == 1 and used[0] == 0:                 # nothing of this mesh moves: leave it as it was
            draws += 1
            continue
        still_twin(f, Block, s['index'])
        draws += skin(f, Block, root, base, s, bone_of[si], c['branches'], nodes)
    group = f.add('NiNode', Name=GROUP_NAME, Flags=JOINT_FLAGS)
    f.blocks[group]['Children'] = nodes
    f.blocks[root]['Children'] = list(f.blocks[root]['Children']) + [group]     # last: the add-on stops looking there
    flags = [b for b in f.blocks if b.type == 'BSXFlags']
    if not flags:                                           # small bushes have none: they get one that says only "animated"
        r = f.blocks[root]
        r['Extra Data List'] = list(r['Extra Data List']) + [f.add('BSXFlags', Name='BSX')]
        flags = [f.blocks[-1]]
        flags[0]['Integer Data'] = 0
    for b in flags:
        b['Integer Data'] |= ANIMATED
    return dict(branches=len(c['branches']), still=len(c['still']), draws_before=before, draws=draws, table=table,
                bone_of=bone_of)


def still_twin(f, Block, index):
    """Put a hidden copy of the untouched mesh beside it, with data of its own."""
    shape = f.blocks[index]
    d = f.blocks[shape['Data']]
    f.blocks.append(Block(d.type, dict(d.fields)))
    twin = Block(shape.type, dict(shape.fields))
    twin['Data'], twin['Name'], twin['Flags'] = len(f.blocks) - 1, FAR_NAME, shape['Flags'] | HIDDEN
    twin['Properties'] = list(shape['Properties'])
    f.blocks.append(twin)
    shape['Name'] = NEAR_NAME
    parent = next(b for b in f.blocks if b.fields and index in b.fields.get('Children', []))
    parent['Children'] = list(parent['Children']) + [len(f.blocks) - 1]


def skin(f, Block, root, base, s, bone_of, branches, nodes):
    """Hang one mesh on the joints. The mesh keeps its own place and vertices."""
    shape = f.blocks[s['index']]
    d = f.blocks[shape['Data']]
    v = np.array(d['Vertices'], float)
    tri = tris(d.fields)
    # own space -> root space, solved from the vertices themselves so nested parents are covered too
    A = np.c_[v, np.ones(len(v))]
    M = np.linalg.lstsq(A, s['v'] - base, rcond=None)[0].T
    assert np.abs(A @ M.T - (s['v'] - base)).max() < 0.02
    scale = float(np.cbrt(np.linalg.det(M[:, :3])))
    r, t = M[:, :3] / scale, M[:, 3]
    inv_r, inv_s = r.T, 1.0 / scale
    used = [int(b) for b in np.unique(bone_of[np.unique(tri)])]
    local = np.full(len(nodes), -1)
    local[used] = range(len(used))
    body = [transform_bytes(inv_r, -inv_s * inv_r @ t, inv_s), struct.pack('<IB', len(used), 1)]
    on = np.zeros(len(v), bool)
    on[np.unique(tri)] = True
    for b in used:
        pivot = np.zeros(3) if b == 0 else branches[b - 1]['pivot'] - base
        ids = np.where((bone_of == b) & on)[0]
        local_v = v[ids]
        mid = (local_v.min(0) + local_v.max(0)) / 2         # in the mesh's own space, then moved into the joint's
        rad = np.linalg.norm(local_v - mid, axis=1).max() * scale
        body += [transform_bytes(r, t - pivot, scale), struct.pack('<4fH', *(scale * r @ mid + t - pivot), rad, len(ids))]
        rec = np.zeros(len(ids), dtype=[('i', '<u2'), ('w', '<f4')])
        rec['i'], rec['w'] = ids, 1.0
        body.append(rec.tobytes())
    lb = np.where(on, local[bone_of], 0)
    part, draws = partition(tri, lb, list(range(len(used))))
    f.blocks.append(Block('NiSkinData', raw=b''.join(body)))
    f.blocks.append(Block('NiSkinPartition', raw=part))
    n = len(f.blocks)
    f.blocks.append(Block('NiSkinInstance', raw=struct.pack('<iiiI', n - 2, n - 1, root, len(used)) +
                          struct.pack('<%di' % len(used), *[nodes[b] for b in used])))
    shape['Skin Instance'] = n
    if shape.type == 'NiTriStrips':                         # faces as a plain list, as half of the game's own models
        shape.type = 'NiTriShape'
        keep = {k: x for k, x in d.fields.items() if k not in ('Num Strips', 'Strip Lengths', 'Has Points', 'Points')}
        keep.update({'Num Triangles': len(tri), 'Has Triangles': 1, 'Triangles': [tuple(map(int, x)) for x in tri],
                     'Num Triangle Points': 3 * len(tri), 'Num Match Groups': 0, 'Match Groups': []})
        d.type, d.fields = 'NiTriShapeData', keep
    for i, q in enumerate(shape['Properties']):             # the shader block is the mesh's own: a shared one is copied
        p = f.blocks[q]
        if p.type == 'BSShaderPPLightingProperty' and not p['Shader Flags'] & SKINNED:
            if sum(q in (b.fields or {}).get('Properties', []) for b in f.blocks) > 1:
                f.blocks.append(Block(p.type, dict(p.fields)))
                shape['Properties'][i] = len(f.blocks) - 1
                p = f.blocks[-1]
            p['Shader Flags'] |= SKINNED
    return draws


def make(src, dst, joints=17, strength=1.0, max_draws=None):
    f = load(src)
    name = src.replace('\\', '/').split('/')[-1].lower()
    rep = sway(f, joints, strength, zlib.crc32(name.encode()), max_draws)
    if rep['branches']:
        with open(dst, 'wb') as o:
            o.write(f.write())
    return rep


def main():
    a = sys.argv[1:]
    opt = {'--joints': 17, '--strength': 1.0}
    for k in list(opt):
        if k in a:
            i = a.index(k)
            opt[k] = type(opt[k])(a[i + 1])
            del a[i:i + 2]
    r = make(a[0], a[1], opt['--joints'], opt['--strength'])
    print('%s: %d branches, %d pieces stay still, draws %d -> %d, angle %.2f..%.2f deg, loops %.1f..%.1f s' % (
        a[0].replace('\\', '/').split('/')[-1], r['branches'], r['still'], r['draws_before'], r['draws'],
        min(b['angle'] for b in r['table']), max(b['angle'] for b in r['table']),
        min(b['loop'] for b in r['table']), max(b['loop'] for b in r['table'])))


if __name__ == '__main__':
    main()
