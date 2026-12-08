#!/usr/bin/env python3
"""poster_vintage.py -- a gentle worn, vintage look for a poster, kept sharp (no blur, no scan lines).

    python poster_vintage.py <in.png> <out.png> [--seed N]

Tefa, 2026-12-08: "could you make that worn and vintage instead? the other one is a bit over the top and blurry".
Every strength is one named number below, so the look can be turned up or down without touching the steps.
Steps: fade (contrast down, blacks lifted), warm paper tint, a little less colour, paper grain, faint stains,
two faint fold creases, a few hair-thin scuffs, worn corners and edges, a soft dark edge.
"""
import argparse

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

CONTRAST = 0.90          # 1.0 = unchanged
BLACK_LIFT = 14          # 0..255 added to the darkest tones
DESATURATE = 0.18        # 0 = full colour, 1 = grey
WARM = (1.04, 1.00, 0.88)
GRAIN = 6.0              # grain strength (0..255 scale)
STAIN = 0.07             # how dark the faint stains get at most
CREASE = 0.10            # fold crease strength
SCUFFS = 40              # hair-thin scuffs
SCUFF_ALPHA = 0.10
EDGE_WEAR = 0.012        # worn border width, share of the shorter side
VIGNETTE = 0.22          # how dark the edges get


def smooth_noise(rng, h, w, scale):
    small = rng.random((max(2, h // scale), max(2, w // scale))).astype(np.float32)
    img = Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    return np.asarray(img, np.float32) / 255.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('out')
    ap.add_argument('--seed', type=int, default=1958)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    im = Image.open(a.src).convert('RGB')
    w, h = im.size
    x = np.asarray(im, np.float32)

    x = (x - 128.0) * CONTRAST + 128.0
    x = BLACK_LIFT + x * (255.0 - BLACK_LIFT) / 255.0
    grey = x @ np.array([0.299, 0.587, 0.114], np.float32)
    x = x * (1 - DESATURATE) + grey[..., None] * DESATURATE
    x = x * np.array(WARM, np.float32)

    x *= (1.0 - STAIN * np.clip(smooth_noise(rng, h, w, 90) * 1.6 - 0.6, 0, 1))[..., None]
    x += rng.normal(0, GRAIN, (h, w))[..., None]

    folds = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(folds)
    d.line([(int(w * 0.50 + rng.integers(-20, 20)), 0), (int(w * 0.50 + rng.integers(-20, 20)), h)], fill=255, width=2)
    d.line([(0, int(h * 0.50 + rng.integers(-15, 15))), (w, int(h * 0.50 + rng.integers(-15, 15)))], fill=255, width=2)
    folds = np.asarray(folds.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255.0
    folds *= 0.5 + 0.5 * smooth_noise(rng, h, w, 40)
    x = x * (1 - CREASE * folds[..., None]) + 235.0 * CREASE * folds[..., None] * 0.6

    sc = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(sc)
    for _ in range(SCUFFS):
        x0, y0 = rng.integers(0, w), rng.integers(0, h)
        ln, ang = rng.integers(20, 140), rng.uniform(0, np.pi)
        d.line([(x0, y0), (x0 + ln * np.cos(ang), y0 + ln * np.sin(ang))], fill=255, width=1)
    sc = np.asarray(sc, np.float32) / 255.0
    x = x * (1 - SCUFF_ALPHA * sc[..., None]) + 240.0 * SCUFF_ALPHA * sc[..., None]

    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx, ny = (xx / (w - 1)) * 2 - 1, (yy / (h - 1)) * 2 - 1
    r = np.sqrt((nx ** 2) * 0.85 + (ny ** 2) * 0.85)
    x *= (1 - VIGNETTE * np.clip(r - 0.55, 0, 1) / 0.6)[..., None]

    edge = min(w, h) * EDGE_WEAR
    dist = np.minimum.reduce([xx, yy, w - 1 - xx, h - 1 - yy])
    rough = edge * (0.4 + 1.2 * smooth_noise(rng, h, w, 12))
    worn = np.clip(1 - dist / np.maximum(rough, 1), 0, 1)
    x = x * (1 - 0.65 * worn[..., None]) + np.array([214, 196, 160], np.float32) * 0.65 * worn[..., None]

    Image.fromarray(np.clip(x, 0, 255).astype(np.uint8)).save(a.out)
    print('saved', a.out, w, 'x', h)


if __name__ == '__main__':
    main()
