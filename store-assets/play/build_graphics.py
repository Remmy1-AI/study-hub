"""Builds Docket Google Play graphics and the launcher icon set.

Usage (from repo root): python3 store-assets/play/build_graphics.py
Requires Pillow. Screenshots are real captures, not generated here.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SRC = HERE / "source"
IMAGES = HERE.parent.parent / "docket-app" / "assets" / "images"

MAROON = (122, 31, 31)
PAPER = (243, 240, 230)
CARD = (255, 252, 244)
OCHRE = (201, 162, 39)
INK = (26, 26, 26)
MUTED = (92, 86, 86)
BLUSH = (238, 223, 223)

SERIF = str(SRC / "LibreBaskerville_700Bold.ttf")
SANS = str(SRC / "DMSans_500Medium.ttf")


def mark(size, fg, accent, scale=1.0, bg=None):
    """Docket 'D' mark with an ochre rule, centred on a size x size canvas."""
    img = Image.new("RGBA", (size, size), bg or (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(SERIF, int(size * 0.62 * scale))
    l, t, r, b = d.textbbox((0, 0), "D", font=font)
    gw, gh = r - l, b - t
    bar_h = max(2, int(size * 0.028 * scale))
    gap = int(size * 0.06 * scale)
    total = gh + gap + bar_h
    top = (size - total) / 2
    x = (size - gw) / 2 - l
    d.text((x, top - t), "D", font=font, fill=fg)
    bar_w = int(gw * 0.78)
    bx = (size - bar_w) // 2
    by = int(top + gh + gap)
    d.rounded_rectangle((bx, by, bx + bar_w, by + bar_h), radius=bar_h // 2, fill=accent)
    return img


def launcher_icons():
    full = mark(1024, PAPER, OCHRE, bg=MAROON + (255,)).convert("RGB")
    full.save(IMAGES / "icon.png")
    Image.new("RGBA", (1024, 1024), MAROON + (255,)).save(IMAGES / "android-icon-background.png")
    # Adaptive foreground: keep artwork inside the central safe zone (~61%).
    mark(1024, PAPER, OCHRE, scale=0.62).save(IMAGES / "android-icon-foreground.png")
    mark(432, (255, 255, 255, 255), (255, 255, 255, 255), scale=0.62).save(
        IMAGES / "android-icon-monochrome.png"
    )
    mark(1024, MAROON, OCHRE, scale=0.7).save(IMAGES / "splash-icon.png")
    mark(48, PAPER, OCHRE, bg=MAROON + (255,)).save(IMAGES / "favicon.png")


def store_icon():
    img = mark(1024, PAPER, OCHRE, bg=MAROON + (255,)).convert("RGB")
    img = img.resize((512, 512), Image.LANCZOS).convert("RGBA")
    img.save(HERE / "icon-512.png", optimize=True)


def feature_graphic():
    W, H = 1024, 500
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # Soft blush disc behind the portrait, as on the website card.
    cx, cy, rad = 235, 270, 205
    d.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=BLUSH)
    # Faint ochre dot grid for texture.
    for gx in range(24, W, 32):
        for gy in range(24, H, 32):
            d.ellipse((gx - 1, gy - 1, gx + 1, gy + 1), fill=(228, 222, 204))
    photo = Image.open(SRC / "yeboah-photo.png").convert("RGBA")
    ph = 478
    pw = round(photo.width * ph / photo.height)
    photo = photo.resize((pw, ph), Image.LANCZOS)
    img.paste(photo, (cx - pw // 2, H - ph), photo)
    # Right panel
    d.rectangle((470, 0, W, H), fill=CARD)
    d.rectangle((470, 40, 471, H - 40), fill=(232, 224, 214))
    title = ImageFont.truetype(SERIF, 112)
    tag = ImageFont.truetype(SANS, 31)
    small = ImageFont.truetype(SANS, 24)
    x = 520
    d.text((x, 130), "Docket", font=title, fill=MAROON)
    d.rounded_rectangle((x + 4, 276, x + 4 + 430, 284), radius=4, fill=OCHRE)
    d.text((x + 2, 312), "UMAT notes, past papers", font=tag, fill=INK)
    d.text((x + 2, 354), "and slides. Study offline.", font=tag, fill=INK)
    d.text((x + 2, 424), "by Mr. Yeboah", font=small, fill=MUTED)
    img.save(HERE / "feature-graphic-1024x500.png", optimize=True)


if __name__ == "__main__":
    import sys

    store_icon()
    feature_graphic()
    if "--launcher" in sys.argv:
        launcher_icons()
