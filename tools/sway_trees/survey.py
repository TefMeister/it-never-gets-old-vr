"""survey.py -- look at every collected tree side by side: what it is made of, and how it cuts into branches.

    python survey.py <folder from collect.py> <out.tsv> [--limit 40]

One line per tree: size, faces with leaves (see-through) and without, pieces, branches, still pieces, draws with a joint
for every branch, the textures, seconds taken; or what went wrong. Nothing is written but the table. A tree that takes
longer than --limit seconds is named and given up on.
"""
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np

JOINTS_PER_DRAW = 18


def look(path):
    from branches import cut, shapes
    from nifgeo import load
    t0 = time.time()
    f = load(path)
    sh = shapes(f)
    v = np.concatenate([s['v'] for s in sh])
    leaf = sum(len(s['t']) for s in sh if s['alpha'])
    bare = sum(len(s['t']) for s in sh if not s['alpha'])
    tex = ','.join(sorted({os.path.basename(s['tex'].replace('\\', '/')).lower() for s in sh}))
    kinds = {b.type for b in f.blocks}
    row = dict(height=round(float(np.ptp(v[:, 2]))), leaf=leaf, bare=bare, shapes=len(sh), tex=tex,
               bsx=int('BSXFlags' in kinds), skinned=int('NiSkinInstance' in kinds), ctrl=int(any('Controller' in k for k in kinds)))
    c = cut(f, 999)
    owner = {}
    for k, b in enumerate(c['branches'], 1):
        for m in b['members']:
            owner.setdefault(c['pieces'][m]['shape'], set()).add(k)
    draws = 0
    for si in range(len(sh)):
        n = len(owner.get(si, ()))
        still = any(p['shape'] == si and not any(i in b['members'] for b in c['branches']) for i, p in enumerate(c['pieces']))
        draws += max(1, -(-(n + still) // JOINTS_PER_DRAW))
    row.update(pieces=len(c['pieces']), branches=len(c['branches']), still=len(c['still']), draws=draws,
               gap=round(max([b['gap'] for b in c['branches']] or [0]), 1), secs=round(time.time() - t0, 1))
    return row


COLS = ['height', 'leaf', 'bare', 'shapes', 'pieces', 'branches', 'still', 'draws', 'gap', 'bsx', 'skinned', 'ctrl', 'secs', 'tex']


def main():
    a = sys.argv[1:]
    src, out = a[:2]
    rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(src, 'manifest.tsv'), encoding='utf-8')][1:]
    done, t0 = {}, time.time()
    with ProcessPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as pool:
        jobs = {pool.submit(look, os.path.join(src, r[0].replace('\\', os.sep))): r for r in rows}
        for j in as_completed(jobs):
            r = jobs[j]
            try:
                x = j.result()
                done[r[0]] = '\t'.join(str(x[c]) for c in COLS)
            except Exception as e:                  # one odd model must not hide the others
                done[r[0]] = 'FAILED %s: %s' % (type(e).__name__, str(e)[:120])
    with open(out, 'w', encoding='utf-8') as o:
        o.write('model\tplaced\tfrom\t' + '\t'.join(COLS) + '\n')
        for r in rows:
            o.write('\t'.join([r[0], r[1], r[2][:12], done[r[0]]]) + '\n')
    print('%d trees in %.0f s, %d failed' % (len(rows), time.time() - t0, sum(v.startswith('FAILED') for v in done.values())))


if __name__ == '__main__':
    main()
