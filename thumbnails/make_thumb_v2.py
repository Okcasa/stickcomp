#!/usr/bin/env python3
"""Build the new thumb_03 in the detailed sleep look.

Art: sleepy character in bed with big moon window (no hair swirl).
Text: Poppins ExtraBold with the "3 HOURS" style white-to-lavender fill and
dark purple 3D offset shadow. "4 HOURS" is big; the other lines are smaller.
"""
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonts", "Poppins-ExtraBold.ttf")
OUT = os.path.join(HERE, "out")
W, H = 1280, 720

PURPLE_DARK = (37, 11, 66)
PURPLE_MID = (48, 16, 82)


def load_bg(path):
    im = Image.open(path).convert("RGB")
    return ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(0.5, 0.5))


def left_shade(im, width=740, strength=105):
    shade = Image.new("L", (W, H), 0)
    px = shade.load()
    for x in range(W):
        a = 0 if x >= width else int(strength * ((1.0 - x / width) ** 1.6))
        for y in range(0, H, 4):
            px[x, y] = px[x, y + 1] = px[x, y + 2] = px[x, y + 3] = a
    dark = Image.new("RGB", (W, H), (4, 6, 20))
    return Image.composite(dark, im, shade)


def fit_size(text, max_w, start):
    size = start
    while size > 10:
        f = ImageFont.truetype(FONT, size)
        bb = f.getbbox(text)
        if bb[2] - bb[0] <= max_w:
            return size
        size -= 1
    return 10


def text_line(text, size, depth=(6, 9), max_w=None):
    """Return an RGBA image with the 3 HOURS style text effect."""
    if max_w:
        size = fit_size(text, max_w, size)
    font = ImageFont.truetype(FONT, size)
    bb = font.getbbox(text)
    ink_w, ink_h = bb[2] - bb[0], bb[3] - bb[1]
    dx, dy = depth
    pad = max(18, max(dx, dy) + 14)
    lw, lh = ink_w + pad * 2, ink_h + pad * 2

    # ink mask
    mask = Image.new("L", (lw, lh), 0)
    md = ImageDraw.Draw(mask)
    md.text((pad - bb[0], pad - bb[1]), text, font=font, fill=255)

    # gradient fill: near-white top to cool lavender-grey bottom
    top = np.array([253, 252, 255], dtype=np.float32)
    bot = np.array([223, 216, 233], dtype=np.float32)
    yy = np.arange(lh, dtype=np.float32)
    t = np.clip((yy - pad) / max(1, ink_h - 1), 0, 1)[:, None]
    grad = (top[None, :] * (1 - t) + bot[None, :] * t).astype(np.uint8)
    grad_img = Image.fromarray(np.repeat(grad[:, None, :], lw, axis=1), "RGB")
    fill = Image.new("RGBA", (lw, lh))
    fill.paste(grad_img, (0, 0), mask)

    # 3D offset block (down-right), solid dark purple
    if dx or dy:
        steps = max(abs(dx), abs(dy))
        depth_mask = Image.new("L", (lw, lh), 0)
        for i in range(1, steps + 1):
            ox = round(dx * i / steps)
            oy = round(dy * i / steps)
            shifted = ImageChops.offset(mask, ox, oy)
            depth_mask = ImageChops.lighter(depth_mask, shifted)
        # keep only outside the letters so the white stays clean
        depth_mask = ImageChops.subtract(depth_mask, mask)
    else:
        depth_mask = Image.new("L", (lw, lh), 0)

    # soft dark shadow under the 3D block
    soft_mask = ImageChops.offset(depth_mask, 2, 3).filter(ImageFilter.GaussianBlur(5))
    soft = Image.new("RGBA", (lw, lh), (7, 4, 18, 0))
    soft.putalpha(soft_mask.point(lambda p: int(p * 0.55)))

    depth_col = Image.new("RGBA", (lw, lh), PURPLE_DARK + (255,))
    depth = Image.new("RGBA", (lw, lh))
    depth.paste(depth_col, (0, 0), depth_mask)

    out = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    out.alpha_composite(soft)
    out.alpha_composite(depth)
    out.alpha_composite(fill)
    return out, pad, ink_w, ink_h, size


def place(base, text, x, y, size, max_w=None, depth=(6, 9)):
    img, pad, ink_w, ink_h, used = text_line(text, size, depth=depth, max_w=max_w)
    base.alpha_composite(img, (x - pad, y - pad))
    print(f"{text!r}: size={used} ink={ink_w}x{ink_h} at ({x},{y})")
    return ink_w, ink_h


def render(art_path, out_path):
    im = left_shade(load_bg(art_path)).convert("RGBA")

    # Main title: large, like the 3 HOURS reference.
    place(im, "4 HOURS", 54, 142, 160, max_w=652, depth=(8, 11))
    # Secondary lines: same font + effect, smaller.
    place(im, "OF WHAT IF", 58, 292, 104, max_w=548, depth=(5, 8))
    place(im, "STICK STORIES", 60, 397, 78, max_w=496, depth=(4, 6))

    im.convert("RGB").save(out_path, quality=94, optimize=True)
    print("wrote", out_path)


if __name__ == "__main__":
    art = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "art_v2", "v2_03_stickman.jpg")
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(OUT, "thumb_03_stick_stories_moon.jpg")
    render(art, out)
