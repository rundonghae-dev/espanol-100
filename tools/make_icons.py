"""Draw the home-screen icons: a saffron azulejo tile on Spanish red."""
import pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
RED, SUN, INK = (200, 16, 46), (255, 199, 44), (59, 29, 0)
FONTS = ["/System/Library/Fonts/Supplemental/Arial Black.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"]


def icon(size):
    s = 4  # draw big, then shrink for smooth edges
    W = size * s
    im = Image.new("RGB", (W, W), RED)
    d = ImageDraw.Draw(im)
    m, r = int(W * 0.17), int(W * 0.07)
    box = (m, m, W - m, W - m)
    d.rounded_rectangle(box, r, fill=SUN)
    q = int(W * 0.2)  # red quarter-circles in the corners, like the tile wall
    x0, y0, x1, y1 = box
    for cx, cy in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
        d.pieslice((cx - q, cy - q, cx + q, cy + q), 0, 360, fill=RED)
    d.rounded_rectangle(box, r, outline=SUN, width=int(W * 0.004))
    font = next((ImageFont.truetype(f, int(W * 0.25)) for f in FONTS if pathlib.Path(f).exists()), ImageFont.load_default())
    d.text((W / 2, W / 2), "100", font=font, fill=INK, anchor="mm")
    im = im.resize((size, size), Image.LANCZOS)
    # keep the corners red: clip the red circles to the tile only
    return im


for name, size in (("icon-192.png", 192), ("icon-512.png", 512), ("apple-touch-icon.png", 180)):
    icon(size).save(ROOT / name)
    print("wrote", name)
