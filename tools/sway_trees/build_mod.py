"""build_mod.py -- make every swaying tree of our mod from the collected originals, and check each one.

    python build_mod.py <folder from collect.py> <output mod folder> [--strength 0.5] [--joints N] [--only part-of-a-name] [--list trees.tsv]

trees.tsv says which trees and how many joints and draws each may have (pick.py writes it). The originals are read, never
changed; the results are other people's models with joints added, so they are never committed here. A tree that fails its
check is not written. Trees are made side by side, on at most half the processor cores. --joints caps every tree.
"""
import os
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor

STRENGTH = 0.5                                  # how far they sway; 1.0 was the first look, Tefa 2026-12-27: "reduce the sway by 50 %"
ONE_PER_BRANCH = 999
HERE = os.path.dirname(os.path.abspath(__file__))


def one(job):
    src, dst, joints, draws, strength = job
    from check_sway import check
    from sway import make
    fd, tmp = tempfile.mkstemp(suffix='.nif')
    os.close(fd)
    t0 = time.time()
    try:
        r = make(src, tmp, joints, strength, draws)
        if not r['branches']:
            return False, 'no branches found: ' + src
        line = check(src, tmp)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(tmp, 'rb') as i, open(dst, 'wb') as o:
            o.write(i.read())
        return True, '%s  %.1f s' % (line.replace(os.path.basename(tmp), os.path.basename(dst)), time.time() - t0)
    except Exception as e:                      # one bad tree must not hide the others; it is reported and not written
        return False, 'FAILED %s: %s %s' % (os.path.basename(src), type(e).__name__, e)
    finally:
        os.remove(tmp)


def option(a, name, default):
    if name not in a:
        return default
    i = a.index(name)
    v = type(default)(a[i + 1])
    del a[i:i + 2]
    return v


def main():
    a = sys.argv[1:]
    strength, cap = option(a, '--strength', STRENGTH), option(a, '--joints', ONE_PER_BRANCH)
    only, trees = option(a, '--only', '').lower(), option(a, '--list', os.path.join(HERE, 'trees.tsv'))
    src, out = a
    jobs = []
    for line in open(trees, encoding='utf-8'):
        model, _, joints, draws, no = (line.rstrip('\n').split('\t') + [''] * 5)[:5]
        if model.startswith('#') or no or only not in model:
            continue
        p = model.replace('\\', os.sep)
        jobs.append((os.path.join(src, p), os.path.join(out, p), min(int(joints) or ONE_PER_BRANCH, cap), int(draws), strength))
    with ProcessPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as pool:
        done = list(pool.map(one, jobs))
    for ok, line in done:
        print(line)
    print('%d of %d trees made, sway strength %.2f' % (sum(ok for ok, _ in done), len(done), strength))
    return 0 if all(ok for ok, _ in done) else 1


if __name__ == '__main__':
    sys.exit(main())
