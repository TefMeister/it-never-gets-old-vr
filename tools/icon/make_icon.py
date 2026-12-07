"""Draws the desktop icon for the Fallout (TTW VR) Lanes helper window.

An original drawing: a mushroom cloud in green-monitor phosphor on dark CRT glass, with one hot
orange core as the focal point. Run: python make_icon.py <out folder>  -> ttw-vr-lanes.ico + .png
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageChops

S = 1024
GLASS = (6, 26, 14)
RIM = (40, 120, 60)
PHOS = (90, 255, 140)
PHOS_DARK = (20, 120, 55)
CORE = (255, 150, 40)
CORE_HOT = (255, 235, 150)


def rounded_mask(size, radius):
    m = Image.new("L", (size, size), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size - 1, size - 1), radius, fill=255)
    return m


def cloud_shape():
    m = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(m)
    # cap: a wide, flat dome with billows on top and a rolling underside
    d.ellipse((190, 190, 834, 500), fill=255)
    for cx, cy, r in [(512, 230, 110), (380, 260, 95), (644, 260, 95), (270, 330, 75), (754, 330, 75),
                      (450, 200, 80), (574, 200, 80)]:
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    for cx in (250, 350, 450, 574, 674, 774):
        d.ellipse((cx - 70, 420, cx + 70, 510), fill=255)
    # stem, narrow at the top, flared at the ground
    d.polygon([(470, 480), (554, 480), (590, 790), (434, 790)], fill=255)
    # collar ring around the stem
    d.ellipse((370, 585, 654, 655), fill=255)
    # base cloud rolling along the ground
    for cx, cy, r in [(512, 820, 120), (380, 845, 95), (644, 845, 95), (270, 865, 70), (754, 865, 70)]:
        d.ellipse((cx - r, cy - r * 0.7, cx + r, cy + r * 0.7), fill=255)
    d.rectangle((200, 860, 824, 900), fill=255)
    return m


def main(out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))

    # glass with a soft lighter middle
    glass = Image.new("RGB", (S, S), GLASS)
    glow = Image.new("L", (S, S), 0)
    ImageDraw.Draw(glow).ellipse((150, 120, 874, 900), fill=70)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    glass = Image.composite(Image.new("RGB", (S, S), (20, 70, 35)), glass, glow)

    cloud = cloud_shape()
    # phosphor fill, darker toward the bottom
    grad = Image.new("RGB", (S, S))
    gd = ImageDraw.Draw(grad)
    for y in range(S):
        t = min(1.0, max(0.0, (y - 150) / 780))
        gd.line((0, y, S, y), fill=tuple(int(PHOS[i] * (1 - t) + PHOS_DARK[i] * t) for i in range(3)))
    halo = cloud.filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.55))
    glass = Image.composite(Image.new("RGB", (S, S), PHOS), glass, halo)
    glass = Image.composite(grad, glass, cloud)

    # inner shading lines (billow edges) for depth
    edge = ImageChops.subtract(cloud, cloud.filter(ImageFilter.MinFilter(25)))
    glass = Image.composite(Image.new("RGB", (S, S), (190, 255, 205)), glass, edge.point(lambda v: v // 2))

    # the hot core under the cap, and a warm streak up the stem
    core = Image.new("L", (S, S), 0)
    cd = ImageDraw.Draw(core)
    cd.ellipse((330, 360, 694, 520), fill=255)
    cd.polygon([(490, 480), (534, 480), (550, 760), (474, 760)], fill=150)
    core = core.filter(ImageFilter.GaussianBlur(45))
    glass = Image.composite(Image.new("RGB", (S, S), CORE), glass, ImageChops.multiply(core, cloud))
    hot = Image.new("L", (S, S), 0)
    ImageDraw.Draw(hot).ellipse((430, 400, 594, 480), fill=255)
    hot = hot.filter(ImageFilter.GaussianBlur(25))
    glass = Image.composite(Image.new("RGB", (S, S), CORE_HOT), glass, hot)

    # rim and rounded corners
    rim = ImageDraw.Draw(glass)
    rim.rounded_rectangle((14, 14, S - 15, S - 15), 170, outline=RIM, width=26)
    img.paste(glass, (0, 0), rounded_mask(S, 180))

    img.save(out / "ttw-vr-lanes.png")
    sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (24, 24), (16, 16)]
    img.resize((256, 256), Image.LANCZOS).save(out / "ttw-vr-lanes.ico", sizes=sizes)
    img.resize((48, 48), Image.LANCZOS).save(out / "ttw-vr-lanes-48.png")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
