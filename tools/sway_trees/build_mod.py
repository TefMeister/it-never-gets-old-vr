"""build_mod.py -- make every swaying tree of our mod from the trees installed in the list, and check each one.

    python build_mod.py <Mod Organizer mods folder> <output mod folder> [--joints 17] [--strength 0.5] [--only part-of-a-name]

The list below says which trees, from which mod. Only trees with leaves or needles (Tefa 2026-12-27). The originals are
read, never changed; the results are other people's models with joints added, so they are never committed here.
A tree that fails its check is not written. Trees are made side by side, one per processor core at most half the cores.
"""
import os
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor

STRENGTH = 0.5                                  # how far they sway; 1.0 was the first look, Tefa 2026-12-27: "reduce the sway by 50 %"
FORESTED = ('TTW DC Flora Overhaul - Forested Edition', 'meshes/Landscape/trees')
TREES = [                                       # how many copies stand in the world: docs/trees-to-sway.md
    (FORESTED, 'TreeWastelandEvergreen03DC.NIF'),
    (FORESTED, 'treeWastelandEvergreen04DC.NIF'),
    (FORESTED, 'treedead01DC.nif'),             # "dead" by name only: every one of these carries leaves or needles
    (FORESTED, 'treedead02DC.nif'),
    (FORESTED, 'treedead03DC.nif'),
    (FORESTED, 'treedead04DC.nif'),
    (FORESTED, 'treedead05DC.nif'),
    (FORESTED, 'treestump01DC.nif'),            # not a stump: a juniper
    (FORESTED, 'treewastelandhardwood01DC.nif'),
    (FORESTED, 'vurt_CY_tree.nif'),
]                                               # left out on purpose: vurt_yucca (a plant in a flowerpot)


def one(job):
    src, dst, joints, strength = job
    from check_sway import check
    from sway import make
    fd, tmp = tempfile.mkstemp(suffix='.nif')
    os.close(fd)
    try:
        r = make(src, tmp, joints, strength)
        if not r['branches']:
            return False, 'no branches found: ' + src
        line = check(src, tmp)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(tmp, 'rb') as i, open(dst, 'wb') as o:
            o.write(i.read())
        return True, line.replace(os.path.basename(tmp), os.path.basename(dst))
    except Exception as e:                      # one bad tree must not hide the others; it is reported and not written
        return False, 'FAILED %s: %s %s' % (os.path.basename(src), type(e).__name__, e)
    finally:
        os.remove(tmp)


def main():
    a = sys.argv[1:]
    joints, strength, only = 17, STRENGTH, ''
    if '--joints' in a:
        i = a.index('--joints'); joints = int(a[i + 1]); del a[i:i + 2]
    if '--strength' in a:
        i = a.index('--strength'); strength = float(a[i + 1]); del a[i:i + 2]
    if '--only' in a:
        i = a.index('--only'); only = a[i + 1].lower(); del a[i:i + 2]
    mods, out = a
    jobs = [(os.path.join(mods, m, d, n), os.path.join(out, d, n), joints, strength) for (m, d), n in TREES if only in n.lower()]
    with ProcessPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as pool:
        done = list(pool.map(one, jobs))
    for ok, line in done:
        print(line)
    print('%d of %d trees made with up to %d joints, sway strength %.2f' % (sum(ok for ok, _ in done), len(done), joints, strength))
    return 0 if all(ok for ok, _ in done) else 1


if __name__ == '__main__':
    sys.exit(main())
