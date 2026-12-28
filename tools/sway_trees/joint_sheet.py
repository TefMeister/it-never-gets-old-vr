"""joint_sheet.py -- pictures of finished swaying trees, every joint its own colour, what stays still in grey.

    python joint_sheet.py <mod folder> <out folder> [--only part-of-a-name] [--per 24]

Sheets of 24 trees, most placed first (the order of trees.tsv), seen from the side. To check by eye: one branch = one
colour, no colour on the trunk, no branch whose far end has another colour than its start.
"""
import colorsys
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

SIZE = 300
HERE = os.path.dirname(os.path.abspath(__file__))


def picture(path):
    from PIL import Image, ImageDraw
    from branches import shapes
    from check_sway import read_skin
    from nifgeo import load
    f = load(path)
    tris, cols, ids = [], [], {}
    for s in shapes(f):
        if s['name'] == 'NGOFar':
            continue
        who = np.tile([0.0, 0.0, 0.0, 1.0], (len(s['v']), 1))      # colour times share, share of the still joint
        b = f.blocks[s['index']]
        if b['Skin Instance'] >= 0:
            _, bones, data, *_ = read_skin(f, b)
            for n, d in zip(bones, data):
                if f.blocks[n]['Controller'] >= 0:
                    q = ids.setdefault(n, len(ids) + 1)
                    who[d[5]['i']] += d[5]['w'][:, None] * np.r_[colorsys.hsv_to_rgb(q * 0.381966 % 1, 0.9, 1.0), -1.0]
        tris.append(s['v'][s['t']])
        cols.append(who[s['t']].mean(1))
    t, c = np.concatenate(tris), np.concatenate(cols)
    lo, hi = t.reshape(-1, 3).min(0), t.reshape(-1, 3).max(0)
    k = (SIZE - 20) / max(hi[0] - lo[0], hi[2] - lo[2])
    im = Image.new('RGB', (SIZE, SIZE + 14), 'white')
    d = ImageDraw.Draw(im)
    x = (t[:, :, 0] - (lo[0] + hi[0]) / 2) * k + SIZE / 2
    y = SIZE - 6 - (t[:, :, 2] - lo[2]) * k + 14
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
    light = 0.55 + 0.45 * np.abs(n[:, 1]) / (np.linalg.norm(n, axis=1) + 1e-9)
    for i in np.argsort(-t[:, :, 1].mean(1)):
        r = (c[i, :3] + 0.6 * max(c[i, 3], 0)) * light[i]           # grey = still, full colour = goes all the way with its joint
        d.polygon([(x[i, j], y[i, j]) for j in range(3)], fill=tuple(int(255 * min(q, 1)) for q in r))
    d.text((3, 1), '%s  %d joints  %.1f m' % (os.path.basename(path)[:30], len(ids), (hi[2] - lo[2]) / 70), fill='black')
    return im


def main():
    a = sys.argv[1:]
    only = per = None
    if '--only' in a:
        i = a.index('--only'); only = a[i + 1].lower(); del a[i:i + 2]
    if '--per' in a:
        i = a.index('--per'); per = int(a[i + 1]); del a[i:i + 2]
    mod, out = a
    per = per or 24
    from PIL import Image
    names = [l.split('\t')[0] for l in open(os.path.join(HERE, 'trees.tsv'), encoding='utf-8') if not l.startswith('#')]
    paths = [p for p in (os.path.join(mod, n.replace('\\', os.sep)) for n in names if not only or only in n) if os.path.exists(p)]
    os.makedirs(out, exist_ok=True)
    with ProcessPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as pool:
        ims = list(pool.map(picture, paths))
    for s in range(0, len(ims), per):
        part = ims[s:s + per]
        w = min(6, len(part))
        sheet = Image.new('RGB', (w * SIZE, -(-len(part) // w) * (SIZE + 14)), 'white')
        for i, im in enumerate(part):
            sheet.paste(im, (i % w * SIZE, i // w * (SIZE + 14)))
        sheet.save(os.path.join(out, 'joints_%d.png' % (s // per + 1)))
    print('%d trees on %d sheet(s)' % (len(ims), -(-len(ims) // per)))


if __name__ == '__main__':
    main()
