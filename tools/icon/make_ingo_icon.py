"""Draws the Mod Organizer desktop icon for IT NEVER GETS OLD: the letters I N G O (Tefa 2026-12-08: "I - yellow
N - orange G - Red O - blue , stands for It Never Gets Old"), two over two so they stay readable at 32 pixels, in
Racing Sans One (Tefa's pick for the list, tools/fonts, SIL Open Font License), on dark glass with a thin rim.
Run: python make_ingo_icon.py <out folder>  -> ingo.ico (16..256) + ingo.png
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 1024
BACK = (14, 14, 18)
RIM = (70, 70, 80)
LETTERS = [("I", (255, 214, 0)), ("N", (255, 128, 0)), ("G", (225, 30, 30)), ("O", (30, 110, 255))]
FONT = Path(__file__).resolve().parent.parent / "fonts" / "RacingSansOne-Regular.ttf"


def draw():
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((8, 8, S - 9, S - 9), 170, fill=BACK + (255,), outline=RIM + (255,), width=18)
    font = ImageFont.truetype(str(FONT), 470)
    cells = [(0, 0), (1, 0), (0, 1), (1, 1)]
    for (ch, col), (cx, cy) in zip(LETTERS, cells):
        x, y = 270 + cx * 470, 285 + cy * 455          # each letter centred in its quarter
        glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        ImageDraw.Draw(glow).text((x, y), ch, font=font, fill=col + (150,), anchor="mm")
        img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(22)))
        d.text((x, y), ch, font=font, fill=col + (255,), anchor="mm", stroke_width=14, stroke_fill=(0, 0, 0, 255))
    return img


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    img = draw()
    img.resize((256, 256), Image.LANCZOS).save(out / "ingo.png")
    img.resize((256, 256), Image.LANCZOS).save(out / "ingo.ico", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    print("written", out / "ingo.ico")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent)
