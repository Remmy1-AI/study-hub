"""Builds marketing-style Play phone screenshots (1080x1920) from real app captures.

Raw captures live in source/app-captures (360x760 @3x, signed out, live Supabase config).
Usage: python3 store-assets/play/build_screenshots.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SRC = HERE / "source"
OUT = HERE / "phone-screenshots"

MAROON = (122, 31, 31)
MAROON_DEEP = (96, 22, 22)
PAPER = (243, 240, 230)
OCHRE = (201, 162, 39)
SERIF = str(SRC / "LibreBaskerville_700Bold.ttf")
SANS = str(SRC / "DMSans_500Medium.ttf")

W, H = 1080, 1920
S = 3  # capture scale (px per dp)
SCREEN_DP = (360, 800)
STATUS_DP, NAV_DP = 24, 16

SCREENS = [
    ("libraries", "01-libraries", ["Every UMAT programme", "in one place"]),
    ("sign-in", "02-sign-in", ["Sign in with", "your phone"]),
    ("sign-up", "03-sign-up", ["Choose your", "programme"]),
    ("profile", "04-profile", ["Browse free,", "no account needed"]),
]


def lum(c):
    return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]


def android_screen(capture):
    """360x780dp screen: status bar + app capture + gesture nav, edge to edge."""
    cap = capture.convert("RGB")
    w, h = SCREEN_DP[0] * S, SCREEN_DP[1] * S
    sb, nb = STATUS_DP * S, NAV_DP * S
    top_c = cap.getpixel((4, 4))
    bot_c = cap.getpixel((4, cap.height - 4))
    img = Image.new("RGB", (w, h), top_c)
    d = ImageDraw.Draw(img)
    d.rectangle((0, h - nb, w, h), fill=bot_c)
    img.paste(cap, (0, sb))
    fg = (255, 255, 255) if lum(top_c) < 140 else (28, 28, 28)

    d.text((22 * S, sb // 2), "12:30", font=ImageFont.truetype(SANS, 13 * S), fill=fg, anchor="lm")
    # right cluster: wifi, signal, battery
    cy = sb // 2
    bx = w - 20 * S
    bw, bh = 22 * S, 11 * S
    d.rounded_rectangle((bx - bw, cy - bh // 2, bx, cy + bh // 2), radius=3 * S, outline=fg, width=int(1.4 * S))
    pad = int(2.2 * S)
    d.rounded_rectangle((bx - bw + pad, cy - bh // 2 + pad, bx - bw + pad + int((bw - 2 * pad) * 0.8), cy + bh // 2 - pad), radius=S, fill=fg)
    d.rectangle((bx + S, cy - 2 * S, bx + 2 * S, cy + 2 * S), fill=fg)
    sx = bx - bw - 10 * S
    d.polygon([(sx - 14 * S, cy + 6 * S), (sx, cy + 6 * S), (sx, cy - 7 * S)], fill=fg)
    wx = sx - 14 * S - 10 * S
    for r in (14, 9, 4):
        d.arc((wx - r * S, cy + 7 * S - r * S, wx + r * S, cy + 7 * S + r * S), 225, 315, fill=fg, width=int(1.8 * S))
    d.ellipse((wx - S, cy + 5 * S, wx + S, cy + 7 * S), fill=fg)
    # camera punch-hole and gesture pill
    ph = 7 * S
    d.ellipse((w // 2 - ph, cy - ph, w // 2 + ph, cy + ph), fill=(8, 8, 10))
    pill_c = fg if lum(bot_c) >= 140 and fg == (28, 28, 28) else (28, 28, 28) if lum(bot_c) >= 140 else (255, 255, 255)
    d.rounded_rectangle((w // 2 - 54 * S // 2 * 1, h - nb // 2 - S, w // 2 + 54 * S // 2, h - nb // 2 + S), radius=S, fill=pill_c)
    return img


def phone(screen, screen_w):
    """Pixel-style phone: dark aluminium frame, rounded display, side buttons."""
    k = 2  # supersample
    sw = screen_w * k
    sh = round(sw * SCREEN_DP[1] / SCREEN_DP[0])
    bez = 15 * k
    ow, oh = sw + 2 * bez, sh + 2 * bez
    pad = 12 * k
    layer = Image.new("RGBA", (ow + 2 * pad, oh + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    r_out = 92 * k
    # side buttons
    for y0, y1 in ((0.20, 0.30), (0.34, 0.50)):
        d.rounded_rectangle((pad + ow - 2 * k, pad + oh * y0, pad + ow + 5 * k, pad + oh * y1), radius=3 * k, fill=(58, 58, 62))
    d.rounded_rectangle((pad, pad, pad + ow, pad + oh), radius=r_out, fill=(34, 34, 37))
    d.rounded_rectangle((pad + 2 * k, pad + 2 * k, pad + ow - 2 * k, pad + oh - 2 * k), radius=r_out - 2 * k, outline=(74, 74, 80), width=2 * k)
    scr = screen.resize((sw, sh), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (sw, sh), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, sw, sh), radius=r_out - bez, fill=255)
    layer.paste(scr, (pad + bez, pad + bez), mask)
    return layer.resize((layer.width // k, layer.height // k), Image.LANCZOS)


def background():
    bg = Image.new("RGB", (W, H), MAROON)
    glow = Image.new("RGB", (W, H), MAROON_DEEP)
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse((-300, 1000, 1380, 2600), fill=255)
    from PIL import ImageFilter
    m = m.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(glow, bg, m)


def build(cap_name, out_name, lines):
    bg = background()
    d = ImageDraw.Draw(bg)
    font = ImageFont.truetype(SERIF, 68)
    y = 110
    for line in lines:
        d.text((W // 2, y), line, font=font, fill=PAPER, anchor="mt")
        y += 88
    d.rounded_rectangle((W // 2 - 70, y + 14, W // 2 + 70, y + 22), radius=4, fill=OCHRE)
    screen = android_screen(Image.open(SRC / "app-captures" / f"{cap_name}.png"))
    ph = phone(screen, 652)
    px = (W - ph.width) // 2
    py = H - ph.height - 40
    shadow = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((px + 12, py + 24, px + ph.width - 12, py + ph.height + 12), radius=90, fill=(0, 0, 0, 110))
    from PIL import ImageFilter
    shadow = shadow.filter(ImageFilter.GaussianBlur(26))
    bg = Image.alpha_composite(bg.convert("RGBA"), shadow)
    bg.alpha_composite(ph, (px, py))
    final = bg.convert("RGB")
    assert final.size == (W, H)
    final.save(OUT / f"{out_name}-1080x1920.png", optimize=True)
    print(out_name, final.size, "phone y", py, "-", py + ph.height, "headline end", y + 22)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.png"):
        old.unlink()
    for args in SCREENS:
        build(*args)
