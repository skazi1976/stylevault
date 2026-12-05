# -*- coding: utf-8 -*-
"""Cut the owner's logo (_src/logo/*.png, transparent, gold + white, made for a dark ground)
into the files the site serves. Run: python -I _src/make_logo_assets.py

  img/logo.png        header/footer logo, 120 px tall (shown at ~48 px, sharp on 2x screens)
  img/logo.webp       same, smaller file
  img/mark-512.png    the woman + crown mark alone, on black, square (schema logo, PWA)
  apple-touch-icon.png 180 px mark on black
  favicon-32.png / favicon-48.png
  img/og.jpg          1200x630 share card: logo centred on black
"""
import glob, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = glob.glob(os.path.join(HERE, "logo", "*.png"))[0]
BLACK = (0, 0, 0, 255)  # the logo haze is pure black, so the ground must be too

im = Image.open(SRC).convert("RGBA")
# the PNG carries a faint black haze, so find the artwork by brightness over black
flat = Image.new("RGBA", im.size, (0, 0, 0, 255)); flat.alpha_composite(im)
lum = flat.convert("L").point(lambda v: 255 if v > 45 else 0)
bbox = lum.getbbox()
logo = im.crop(bbox)
lum = lum.crop(bbox)
os.makedirs(os.path.join(ROOT, "img"), exist_ok=True)

h = 120
w = round(logo.width * h / logo.height)
small = logo.resize((w, h), Image.LANCZOS)
small.save(os.path.join(ROOT, "img", "logo.png"), optimize=True)
small.save(os.path.join(ROOT, "img", "logo.webp"), quality=90, method=6)
print("logo", small.size)

# the mark: left part, up to the gap before the S of StyleVault
cols = [any(lum.getpixel((x, y)) for y in range(lum.height)) for x in range(lum.width)]
# first empty column after 20% of the width = gap between the mark and the word
gap = next(x for x in range(int(lum.width * .2), lum.width) if not cols[x])
mark = logo.crop(lum.crop((0, 0, gap, lum.height)).getbbox())
print("mark", mark.size, "gap at", gap)


def on_black(img, size, pad=.1):
    c = Image.new("RGBA", (size, size), BLACK)
    inner = int(size * (1 - 2 * pad))
    s = min(inner / img.width, inner / img.height)
    r = img.resize((max(1, round(img.width * s)), max(1, round(img.height * s))), Image.LANCZOS)
    c.alpha_composite(r, ((size - r.width) // 2, (size - r.height) // 2))
    return c.convert("RGB")


on_black(mark, 512).save(os.path.join(ROOT, "img", "mark-512.png"), optimize=True)
on_black(mark, 180).save(os.path.join(ROOT, "apple-touch-icon.png"), optimize=True)
on_black(mark, 48, .04).save(os.path.join(ROOT, "favicon-48.png"), optimize=True)
on_black(mark, 32, .03).save(os.path.join(ROOT, "favicon-32.png"), optimize=True)
on_black(mark, 48, .04).save(os.path.join(ROOT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])

og = Image.new("RGBA", (1200, 630), BLACK)
s = min(1000 / logo.width, 420 / logo.height)
r = logo.resize((round(logo.width * s), round(logo.height * s)), Image.LANCZOS)
og.alpha_composite(r, ((1200 - r.width) // 2, (630 - r.height) // 2))
og.convert("RGB").save(os.path.join(ROOT, "img", "og.jpg"), quality=86, optimize=True)
print("done")
