#!/usr/bin/env python3
"""Placeholder backgrounds for Layover, drawn with Pillow: flat, soft, night-time airport.

    python3 tools/make_backgrounds.py           (needs Pillow)
    python3 tools/make_backgrounds.py --force   (also redraws backgrounds that already have a picture)

Writes game/images/bg/bg_<place>.webp (1920x1080) and game/images/map/map_base.png.
These stand in until real art exists: a real file with the same name replaces one, nothing else changes.
Since 19 Dec 2026 every background is real art (art/backgrounds.md), so without --force the script leaves
game/images/bg/ alone and only redraws the map.
"""
import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
BG = ROOT / "game" / "images" / "bg"
MAP = ROOT / "game" / "images" / "map"
FONT = ROOT / "game" / "fonts" / "Lexend-SemiBold.ttf"
FONT_REG = ROOT / "game" / "fonts" / "Lexend-Regular.ttf"
W, H = 1920, 1080

NAVY = (11, 13, 28)
GOLD = (242, 196, 109)


def font(size, bold=True):
    return ImageFont.truetype(str(FONT if bold else FONT_REG), size)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def vgrad(w, h, stops):
    """Vertical gradient from a list of (t, colour)."""
    img = Image.new("RGB", (1, h))
    px = img.load()
    for y in range(h):
        t = y / max(1, h - 1)
        for i in range(len(stops) - 1):
            t0, c0 = stops[i]
            t1, c1 = stops[i + 1]
            if t0 <= t <= t1:
                px[0, y] = lerp(c0, c1, (t - t0) / max(1e-6, t1 - t0))
                break
    return img.resize((w, h)).convert("RGBA")


def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def add_glow(img, shapes, blur, strength=1.0):
    """shapes: list of (kind, box, colour). Drawn on a layer, blurred, added on top (screen-like)."""
    g = Image.new("RGB", img.size, (0, 0, 0))
    d = ImageDraw.Draw(g)
    for kind, box, col in shapes:
        col = tuple(int(c * strength) for c in col[:3])
        if kind == "ellipse":
            d.ellipse(box, fill=col)
        elif kind == "rect":
            d.rectangle(box, fill=col)
        elif kind == "line":
            d.line(box, fill=col, width=6)
    g = g.filter(ImageFilter.GaussianBlur(blur))
    base = img.convert("RGB")
    out = ImageChops.add(base, g)
    out = out.convert("RGBA")
    return out


def vignette(img, amount=0.55):
    v = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(v)
    d.ellipse((-W * 0.25, -H * 0.35, W * 1.25, H * 1.35), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(220))
    dark = Image.new("RGBA", img.size, (5, 6, 14, 255))
    mask = v.point(lambda p: int((255 - p) * amount))
    img = img.copy()
    img.paste(dark, (0, 0), mask)
    return img


def rr(d, box, r, fill, outline=None, width=1):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def night_sky(w, h, seed=1, horizon=(56, 40, 92)):
    rnd = random.Random(seed)
    sky = vgrad(w, h, [(0, (6, 8, 22)), (0.6, (18, 18, 48)), (1, horizon)])
    d = ImageDraw.Draw(sky)
    for _ in range(int(w * h / 9000)):
        x, y = rnd.randrange(w), rnd.randrange(int(h * 0.7))
        a = rnd.randint(60, 200)
        d.point((x, y), fill=(a, a, a + 30 if a < 225 else 255))
    return sky


def snow(img, seed=3, n=900, box=None, size=(1, 4), alpha=(80, 210)):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = box or (0, 0, W, H)
    s = layer()
    d = ImageDraw.Draw(s)
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        r = rnd.uniform(*size)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(235, 240, 255, rnd.randint(*alpha)))
    s = s.filter(ImageFilter.GaussianBlur(0.8))
    img.alpha_composite(s)
    return img


def plane(d, x, y, s=1.0, col=(22, 24, 44), windows=True):
    """A side-on airliner, nose to the right, at (x, y) = bottom left of the fuselage."""
    L, Hh = 900 * s, 110 * s
    d.rounded_rectangle((x, y - Hh, x + L, y), int(Hh / 2), fill=col)
    d.polygon([(x + L - 60 * s, y - Hh), (x + L + 70 * s, y - Hh * 0.45), (x + L - 40 * s, y)], fill=col)
    d.polygon([(x + 40 * s, y - Hh + 10 * s), (x - 30 * s, y - Hh - 200 * s), (x + 60 * s, y - Hh - 200 * s), (x + 190 * s, y - Hh + 10 * s)], fill=col)
    d.polygon([(x + 330 * s, y - 30 * s), (x + 470 * s, y + 70 * s), (x + 560 * s, y + 70 * s), (x + 520 * s, y - 30 * s)], fill=col)
    d.rounded_rectangle((x + 420 * s, y + 10 * s, x + 560 * s, y + 60 * s), int(25 * s), fill=col)
    if windows:
        for i in range(26):
            wx = x + 170 * s + i * 26 * s
            d.ellipse((wx, y - Hh * 0.62, wx + 11 * s, y - Hh * 0.62 + 14 * s), fill=(255, 214, 150))
    d.ellipse((x + 3 * s, y - Hh - 205 * s, x + 18 * s, y - Hh - 190 * s), fill=(255, 60, 60))


def window_wall(img, box, seed=1, plane_at=None, runway=True, mullions=6, heavy_snow=False):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    sky = night_sky(w, h, seed)
    d = ImageDraw.Draw(sky)
    # far city glow and runway lights
    hy = int(h * 0.78)
    d.rectangle((0, hy, w, h), fill=(16, 14, 30))
    if runway:
        rnd = random.Random(seed + 5)
        for i in range(0, w, 34):
            d.ellipse((i, hy + 10, i + 6, hy + 16), fill=(90, 140, 255))
        for i in range(0, w, 52):
            d.ellipse((i + 10, hy + 40, i + 18, hy + 48), fill=(255, 196, 90))
        for _ in range(40):
            cx = rnd.randrange(w)
            d.ellipse((cx, hy - 6, cx + 3, hy - 3), fill=(255, 230, 180))
    if plane_at is not None:
        px, scale = plane_at
        plane(d, px, hy + 30, scale)
    img.alpha_composite(sky, (x0, y0))
    g = add_glow(Image.new("RGBA", (w, h), (0, 0, 0, 255)), [("rect", (0, hy - 30, w, hy + 50), (60, 50, 110))], 40)
    glow_layer = ImageChops.add(img.crop(box).convert("RGB"), g.convert("RGB")).convert("RGBA")
    img.paste(glow_layer, (x0, y0))
    snow(img, seed + 7, n=1500 if heavy_snow else 500, box=box, size=(1, 3.5 if heavy_snow else 2.5))
    d = ImageDraw.Draw(img)
    for i in range(mullions + 1):
        mx = x0 + int(i * w / mullions)
        d.rectangle((mx - 5, y0, mx + 5, y1), fill=(14, 15, 28))
    d.rectangle((x0, y0 - 8, x1, y0 + 6), fill=(14, 15, 28))
    d.rectangle((x0, y1 - 6, x1, y1 + 8), fill=(14, 15, 28))
    return img


def floor(img, y, top=(34, 32, 50), bottom=(14, 14, 24), reflections=()):
    f = vgrad(W, H - y, [(0, top), (1, bottom)])
    img.alpha_composite(f, (0, y))
    if reflections:
        g = Image.new("RGB", img.size, (0, 0, 0))
        d = ImageDraw.Draw(g)
        for x, col, wdt in reflections:
            d.rectangle((x - wdt, y + 10, x + wdt, H), fill=col)
        g = g.filter(ImageFilter.GaussianBlur(26))
        img = ImageChops.add(img.convert("RGB"), g.point(lambda p: int(p * 0.35))).convert("RGBA")
    return img


def ceiling_lights(img, y, n=7, col=(255, 236, 200), size=(80, 18), x0=80, x1=W - 80):
    shapes = []
    d = ImageDraw.Draw(img)
    for i in range(n):
        cx = x0 + (x1 - x0) * (i + 0.5) / n
        box = (cx - size[0], y - size[1], cx + size[0], y + size[1])
        d.ellipse(box, fill=col)
        shapes.append(("ellipse", (box[0] - 20, box[1] - 10, box[2] + 20, box[3] + 40), tuple(int(c * 0.6) for c in col)))
    return add_glow(img, shapes, 40)


def seats(d, y, x0, x1, col=(28, 30, 52), seat=70, gap=10, h=70, back=60):
    x = x0
    while x + seat <= x1:
        rr(d, (x, y - back - h * 0.25, x + seat, y - h * 0.3), 14, fill=lerp(col, (0, 0, 0), 0.25))
        rr(d, (x - 2, y - h * 0.4, x + seat + 2, y), 12, fill=col)
        x += seat + gap
    d.rectangle((x0, y, x - gap, y + 10), fill=lerp(col, (0, 0, 0), 0.4))
    for lx in (x0 + 20, x - gap - 30):
        d.rectangle((lx, y + 10, lx + 10, y + 50), fill=lerp(col, (0, 0, 0), 0.5))


def sign(img, box, text, bg=(18, 20, 36), fg=GOLD, size=44, glow=True, sub=None):
    d = ImageDraw.Draw(img)
    rr(d, box, 12, fill=bg, outline=lerp(fg, bg, 0.6), width=2)
    f = font(size)
    tw = d.textlength(text, font=f)
    cx = (box[0] + box[2]) / 2
    ty = box[1] + (box[3] - box[1]) / 2 - size * 0.62 - (size * 0.4 if sub else 0)
    d.text((cx - tw / 2, ty), text, font=f, fill=fg)
    if sub:
        fs = font(int(size * 0.5), bold=False)
        sw = d.textlength(sub, font=fs)
        d.text((cx - sw / 2, ty + size * 1.2), sub, font=fs, fill=lerp(fg, (255, 255, 255), 0.3))
    if glow:
        img = add_glow(img, [("rect", box, tuple(int(c * 0.35) for c in fg))], 30)
    return img


def neon(img, xy, text, col, size=60):
    t = layer()
    d = ImageDraw.Draw(t)
    d.text(xy, text, font=font(size), fill=col + (255,))
    blur = t.filter(ImageFilter.GaussianBlur(14))
    img.alpha_composite(blur)
    img.alpha_composite(blur)
    img.alpha_composite(t)
    return img


def finish(img, name, vig=0.5):
    out = BG / ("bg_%s.webp" % name)
    if out.exists() and "--force" not in sys.argv:
        print("bg_%s: kept (a picture is already there; --force draws over it)" % name)
        return
    img = vignette(img, vig)
    BG.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out, quality=88)
    print("bg_%s" % name)


# ---------------------------------------------------------------- the places

def gate_b12(fireworks=False, name="gate_b12"):
    img = vgrad(W, H, [(0, (20, 20, 36)), (1, (12, 12, 22))])
    img = window_wall(img, (0, 90, W, 640), seed=11, plane_at=(760, 0.95), mullions=7)
    if fireworks:
        rnd = random.Random(4)
        shapes = []
        fw = layer()
        d = ImageDraw.Draw(fw)
        for cx, cy, col in ((330, 230, (255, 190, 90)), (1480, 190, (255, 120, 170)), (1100, 300, (140, 200, 255))):
            for k in range(36):
                a = k * math.tau / 36
                r = rnd.uniform(70, 130)
                d.line((cx + math.cos(a) * 18, cy + math.sin(a) * 18, cx + math.cos(a) * r, cy + math.sin(a) * r), fill=col + (220,), width=3)
            shapes.append(("ellipse", (cx - 110, cy - 110, cx + 110, cy + 110), tuple(int(c * 0.35) for c in col)))
        img.alpha_composite(fw.filter(ImageFilter.GaussianBlur(1.2)))
        img = add_glow(img, shapes, 50)
    img = floor(img, 640, reflections=[(300, (60, 50, 30), 40), (1640, (60, 50, 30), 40)])
    img = ceiling_lights(img, 40, n=6)
    d = ImageDraw.Draw(img)
    # gate desk on the left
    rr(d, (90, 560, 520, 760), 18, fill=(30, 32, 56))
    d.rectangle((90, 560, 520, 590), fill=(48, 52, 86))
    img = sign(img, (110, 400, 500, 520), "B12", size=72, sub="LISBON  ·  AW 318")
    # departure board on the right
    d = ImageDraw.Draw(img)
    rr(d, (1330, 360, 1830, 560), 14, fill=(8, 9, 18), outline=(60, 62, 90), width=3)
    f = font(30)
    fr = font(28, bold=False)
    rows = [("AW 318", "LISBON", "DELAYED 23:40", (255, 176, 70)), ("KQ 211", "OSLO", "BOARDING", (120, 220, 140)),
            ("NB 904", "PARIS", "CANCELLED", (255, 90, 90)), ("AW 122", "ROME", "22:15", (200, 205, 230))]
    for i, (fl, city, st, col) in enumerate(rows):
        yy = 382 + i * 42
        d.text((1356, yy), fl, font=f, fill=(230, 230, 240))
        d.text((1500, yy), city, font=fr, fill=(200, 205, 230))
        d.text((1640, yy), st, font=font(24), fill=col)
    img = add_glow(img, [("rect", (1330, 360, 1830, 560), (40, 30, 10))], 40)
    d = ImageDraw.Draw(img)
    seats(d, 900, 160, 1000)
    seats(d, 1010, 700, 1800, col=(24, 26, 46), seat=86, h=86, back=74)
    finish(img, name)


def transit():
    """Between two places: a plain stretch of terminal. A long window wall with the runway and the snow, a moving
    walkway, the ceiling lights, a hanging sign. The same picture every time you go somewhere (the loading screen)."""
    img = vgrad(W, H, [(0, (20, 20, 36)), (1, (12, 12, 22))])
    img = window_wall(img, (0, 120, W, 600), seed=23, plane_at=(1180, 0.8), mullions=9)
    img = floor(img, 600, reflections=[(520, (50, 46, 40), 36), (1400, (50, 46, 40), 36)])
    img = ceiling_lights(img, 50, n=8)
    d = ImageDraw.Draw(img)
    # the moving walkway, running away from you along the window
    d.polygon([(260, H), (1660, H), (1160, 640), (760, 640)], fill=(26, 28, 44))
    d.polygon([(330, H), (1590, H), (1130, 648), (790, 648)], fill=(36, 38, 58))
    for k in range(1, 14):
        yy = 648 + (H - 648) * (k / 14) ** 1.6
        xl = 790 - (790 - 330) * (yy - 648) / (H - 648)
        xr = 1130 + (1590 - 1130) * (yy - 648) / (H - 648)
        d.line((xl, yy, xr, yy), fill=(46, 48, 70), width=2)
    for side in (-1, 1):
        x0, x1 = (790, 330) if side == -1 else (1130, 1590)
        d.line((x0, 640, x1, H), fill=(120, 126, 170), width=6)
    img = add_glow(img, [("rect", (330, 1000, 1590, 1080), (30, 34, 60))], 40)
    img = sign(img, (640, 210, 1280, 300), "Gates B  ·  C  ·  Lounges", size=38, sub="Duty Free  ·  Food court  ·  Toilets")
    finish(img, "transit")


def concourse():
    """The atrium walkway, shop fronts either side. The two kiosks (florist, newsstand) stand in front of it."""
    img = vgrad(W, H, [(0, (24, 24, 44)), (0.5, (30, 28, 48)), (1, (12, 12, 22))])
    d = ImageDraw.Draw(img)
    vx, vy = W / 2, 470
    # side shop fronts in perspective
    shops = [((255, 150, 200), "DUTY FREE"), ((120, 200, 255), "PHARMACY"), ((255, 196, 100), "BEAN THERE"), ((170, 140, 255), "BOOKS")]
    for side in (-1, 1):
        for i, (col, name) in enumerate(shops):
            t0, t1 = 0.12 + i * 0.2, 0.28 + i * 0.2
            xa = vx + side * (W / 2) * (1 - t0)
            xb = vx + side * (W / 2) * (1 - t1)
            top_a, top_b = vy - 420 * (1 - t0), vy - 420 * (1 - t1)
            bot_a, bot_b = vy + 520 * (1 - t0), vy + 520 * (1 - t1)
            c = col if side == -1 else tuple(col[::-1])
            d.polygon([(xa, top_a + 90 * (1 - t0)), (xb, top_b + 90 * (1 - t1)), (xb, bot_b), (xa, bot_a)], fill=lerp(c, (20, 20, 36), 0.72))
            d.polygon([(xa, top_a + 40 * (1 - t0)), (xb, top_b + 40 * (1 - t1)), (xb, top_b + 90 * (1 - t1)), (xa, top_a + 90 * (1 - t0))], fill=lerp(c, (20, 20, 36), 0.25))
    # floor
    d.polygon([(0, H), (W, H), (vx + 60, vy + 20), (vx - 60, vy + 20)], fill=(30, 30, 46))
    for k in range(-8, 9):
        d.line((vx + k * 8, vy + 20, vx + k * 260, H), fill=(40, 40, 60), width=2)
    # ceiling
    d.polygon([(0, 0), (W, 0), (vx + 60, vy - 330), (vx - 60, vy - 330)], fill=(18, 18, 32))
    shapes = []
    for i in range(9):
        t = i / 9
        yy = vy - 330 * (1 - t) ** 0.1 * 0 - (vy - 20) * (1 - t) + 40
        ww = 260 * (1 - t) + 10
        box = (vx - ww, yy - 8 * (1 - t) - 2, vx + ww, yy + 8 * (1 - t) + 2)
        d.ellipse(box, fill=(255, 240, 210))
        shapes.append(("ellipse", box, (120, 110, 90)))
    img = add_glow(img, shapes, 30)
    img = sign(img, (vx - 330, 150, vx + 330, 250), "Gates B1–B20  ·  C21–C40", size=40)
    img = sign(img, (vx - 160, 290, vx + 160, 350), "Info  ·  Toilets", size=28, fg=(200, 210, 240))
    return img


def florist():
    """The florist's kiosk in the winter garden: striped awning, buckets of flowers, palms, a fountain switched off."""
    img = concourse()
    d = ImageDraw.Draw(img)
    # palms either side
    for px in (180, 1740):
        d.rectangle((px - 10, 520, px + 10, 900), fill=(40, 34, 30))
        for k in range(7):
            a = -math.pi / 2 + (k - 3) * 0.45
            d.line((px, 520, px + 170 * math.cos(a), 520 + 120 * math.sin(a) + 60), fill=(36, 80, 56), width=18)
    # the kiosk
    rr(d, (560, 600, 1360, 900), 12, fill=(44, 36, 40))
    for i in range(10):
        d.polygon([(520 + i * 88, 520), (608 + i * 88, 520), (608 + i * 88, 600), (520 + i * 88, 600)],
                  fill=(236, 226, 214) if i % 2 == 0 else (200, 80, 96))
    flowers = [(255, 200, 60), (220, 60, 80), (250, 160, 190), (30, 20, 30), (255, 250, 240), (180, 120, 230)]
    rnd = random.Random(31)
    for b in range(8):
        bx = 610 + b * 92
        rr(d, (bx, 800, bx + 70, 880), 8, fill=(90, 96, 110))
        col = flowers[b % len(flowers)]
        for _ in range(14):
            fx, fy = bx + rnd.randint(6, 64), 740 + rnd.randint(0, 60)
            d.ellipse((fx - 10, fy - 10, fx + 10, fy + 10), fill=col)
    img = sign(img, (760, 440, 1160, 510), "FLOWERS", size=34, fg=(255, 220, 230), glow=False)
    finish(img, "florist")


def newsstand():
    """Read & Go, by the security exit: a wall of magazines, a wall of sweets, the till."""
    img = concourse()
    d = ImageDraw.Draw(img)
    rr(d, (420, 420, 1500, 920), 10, fill=(30, 30, 44))
    rnd = random.Random(37)
    for row in range(5):
        for col in range(9):
            x0, y0 = 450 + col * 58, 450 + row * 88
            c = (rnd.randint(120, 255), rnd.randint(80, 230), rnd.randint(80, 230))
            d.rectangle((x0, y0, x0 + 48, y0 + 72), fill=c)
    for row in range(6):
        for col in range(14):
            x0, y0 = 990 + col * 34, 450 + row * 60
            c = [(255, 90, 90), (255, 210, 80), (120, 200, 255), (160, 255, 140), (250, 140, 220)][(row + col) % 5]
            rr(d, (x0, y0, x0 + 28, y0 + 44), 6, fill=c)
    rr(d, (700, 800, 1220, 920), 8, fill=(56, 52, 70))
    img = sign(img, (760, 340, 1160, 410), "READ & GO", size=34, fg=(255, 230, 160))
    finish(img, "newsstand")


def klara_flat():
    """Klara's flat in Alfama at night: candles everywhere, the projector on the wall, two glasses, the window."""
    img = vgrad(W, H, [(0, (26, 20, 26)), (1, (10, 8, 12))])
    d = ImageDraw.Draw(img)
    # window, right: the church across the street, lit
    rr(d, (1300, 140, 1760, 700), 6, fill=(16, 22, 46))
    d.rectangle((1340, 300, 1720, 700), fill=(200, 186, 160))
    for k in range(4):
        d.rectangle((1370 + k * 92, 380, 1410 + k * 92, 470), fill=(60, 52, 48))
    d.line((1530, 140, 1530, 700), fill=(30, 24, 26), width=10)
    # the projector's square of light on the left wall
    img = add_glow(img, [("rect", (160, 160, 1000, 640), (120, 130, 170))], 18, 1.2)
    d = ImageDraw.Draw(img)
    d.rectangle((200, 200, 960, 600), fill=(96, 104, 140))
    # table with two glasses
    floorline = 760
    d.rectangle((0, floorline, W, H), fill=(40, 28, 26))
    rr(d, (700, 700, 1240, 760), 8, fill=(70, 46, 34))
    for gx in (900, 1000):
        d.polygon([(gx, 640), (gx + 30, 640), (gx + 22, 690), (gx + 8, 690)], fill=(230, 220, 200))
        d.line((gx + 15, 690, gx + 15, 700), fill=(230, 220, 200), width=3)
    # candles
    shapes = []
    rnd = random.Random(41)
    for _ in range(22):
        cx, cy = rnd.randint(80, 1840), rnd.choice([700, 720, 740, 900, 960, 1000])
        d.rectangle((cx - 6, cy - 26, cx + 6, cy), fill=(240, 230, 210))
        shapes.append(("ellipse", (cx - 26, cy - 60, cx + 26, cy - 14), (255, 170, 70)))
    img = add_glow(img, shapes, 22, 1.3)
    finish(img, "klara_flat", vig=0.6)


def cafe():
    img = vgrad(W, H, [(0, (40, 26, 22)), (1, (16, 12, 12))])
    img = window_wall(img, (1080, 70, 1880, 560), seed=21, mullions=4)
    img = floor(img, 700, top=(52, 36, 30), bottom=(20, 14, 12), reflections=[(400, (90, 60, 20), 60)])
    d = ImageDraw.Draw(img)
    # menu board
    rr(d, (120, 250, 700, 580), 16, fill=(24, 30, 26), outline=(90, 70, 50), width=6)
    f, fs = font(44), font(30, bold=False)
    d.text((160, 275), "BEAN THERE", font=f, fill=(255, 220, 160))
    for i, (it, pr) in enumerate([("Flat white", "4.90"), ("Oat latte", "5.40"), ("Hot chocolate", "4.60"), ("Matcha (pink, why)", "5.90"), ("Croissant", "3.80")]):
        d.text((160, 345 + i * 44), it, font=fs, fill=(230, 230, 220))
        d.text((580, 345 + i * 44), pr, font=fs, fill=(255, 220, 160))
    # counter + machine
    rr(d, (60, 600, 1040, 820), 14, fill=(70, 44, 32))
    d.rectangle((60, 600, 1040, 630), fill=(110, 78, 58))
    rr(d, (740, 470, 1000, 600), 16, fill=(150, 150, 160))
    rr(d, (760, 490, 980, 540), 10, fill=(60, 60, 70))
    for i in range(3):
        d.rectangle((790 + i * 70, 540, 810 + i * 70, 580), fill=(40, 40, 46))
    # pendant lamps
    shapes = []
    for x in (260, 560, 860):
        d.line((x, 0, x, 160), fill=(30, 20, 16), width=4)
        d.pieslice((x - 60, 130, x + 60, 230), 180, 360, fill=(220, 160, 80))
        shapes.append(("ellipse", (x - 110, 150, x + 110, 300), (140, 90, 30)))
    img = add_glow(img, shapes, 60)
    d = ImageDraw.Draw(img)
    for x in (1200, 1560):
        rr(d, (x - 120, 820, x + 120, 850), 12, fill=(80, 54, 40))
        d.rectangle((x - 8, 850, x + 8, 1000), fill=(40, 28, 22))
    finish(img, "cafe")


def library():
    img = vgrad(W, H, [(0, (26, 22, 36)), (1, (12, 10, 18))])
    rnd = random.Random(31)
    d = ImageDraw.Draw(img)
    palette = [(120, 40, 60), (40, 70, 110), (160, 120, 60), (60, 90, 60), (90, 60, 120), (190, 170, 140), (30, 30, 40), (140, 60, 40)]
    for sx0, sx1 in ((40, 700), (1280, 1880)):
        rr(d, (sx0, 80, sx1, 880), 8, fill=(46, 30, 24))
        for row in range(7):
            yb = 180 + row * 110
            d.rectangle((sx0 + 16, yb, sx1 - 16, yb + 12), fill=(70, 46, 34))
            x = sx0 + 24
            while x < sx1 - 40:
                bw = rnd.randint(14, 34)
                bh = rnd.randint(60, 92)
                d.rectangle((x, yb - bh, x + bw, yb), fill=lerp(rnd.choice(palette), (0, 0, 0), rnd.uniform(0.1, 0.45)))
                x += bw + rnd.randint(1, 4)
    img = window_wall(img, (740, 120, 1240, 640), seed=33, mullions=2)
    img = floor(img, 860, top=(48, 30, 36), bottom=(18, 12, 16))
    d = ImageDraw.Draw(img)
    # rug + armchairs
    d.ellipse((520, 880, 1400, 1060), fill=(80, 30, 40))
    for cx in (640, 1280):
        rr(d, (cx - 130, 740, cx + 130, 900), 40, fill=(110, 40, 50))
        rr(d, (cx - 100, 800, cx + 100, 920), 30, fill=(130, 50, 60))
    # reading lamp
    d.line((960, 620, 960, 900), fill=(40, 30, 20), width=8)
    d.pieslice((890, 560, 1030, 680), 180, 360, fill=(240, 200, 130))
    img = add_glow(img, [("ellipse", (820, 560, 1100, 820), (150, 110, 50)), ("ellipse", (500, 850, 1420, 1060), (60, 40, 20))], 70)
    img = sign(img, (790, 40, 1190, 110), "QUIET ZONE  ·  LIBRARY", size=30, fg=(220, 200, 255))
    finish(img, "library")


def duty_free():
    img = vgrad(W, H, [(0, (40, 34, 46)), (1, (20, 16, 24))])
    rnd = random.Random(41)
    d = ImageDraw.Draw(img)
    for bx0, bx1, base in ((60, 860, (255, 200, 120)), (1060, 1860, (255, 150, 200))):
        rr(d, (bx0, 140, bx1, 860), 10, fill=(236, 230, 236))
        rr(d, (bx0 + 14, 154, bx1 - 14, 846), 8, fill=(56, 48, 60))
        for row in range(4):
            yb = 320 + row * 170
            d.rectangle((bx0 + 14, yb, bx1 - 14, yb + 10), fill=(230, 220, 230))
            x = bx0 + 30
            while x < bx1 - 60:
                bw = rnd.randint(30, 50)
                bh = rnd.randint(70, 140)
                col = lerp(base, (rnd.randint(40, 255), rnd.randint(40, 200), rnd.randint(40, 200)), 0.5)
                rr(d, (x, yb - bh, x + bw, yb), 10, fill=col)
                d.rectangle((x + bw / 2 - 6, yb - bh - 18, x + bw / 2 + 6, yb - bh), fill=(40, 40, 40))
                x += bw + rnd.randint(10, 22)
    img = add_glow(img, [("rect", (60, 140, 860, 860), (70, 50, 30)), ("rect", (1060, 140, 1860, 860), (70, 30, 50))], 60)
    img = floor(img, 860, top=(230, 226, 232), bottom=(150, 146, 156))
    d = ImageDraw.Draw(img)
    rr(d, (720, 760, 1200, 900), 16, fill=(30, 26, 36))
    d.rectangle((720, 760, 1200, 784), fill=GOLD)
    img = sign(img, (700, 30, 1220, 120), "DUTY FREE", size=56, bg=(26, 22, 30))
    finish(img, "duty_free", 0.35)


def food_court():
    img = vgrad(W, H, [(0, (22, 18, 34)), (1, (12, 10, 20))])
    d = ImageDraw.Draw(img)
    for x0, col in ((60, (255, 90, 90)), (680, (255, 200, 80)), (1300, (90, 200, 255))):
        rr(d, (x0, 160, x0 + 560, 560), 10, fill=lerp(col, (16, 14, 26), 0.82))
        rr(d, (x0 + 20, 420, x0 + 540, 560), 8, fill=lerp(col, (16, 14, 26), 0.6))
    img = neon(img, (150, 210), "RAMEN 24h", (255, 110, 110), 70)
    img = neon(img, (760, 210), "BURGER LAB", (255, 210, 90), 70)
    img = neon(img, (1380, 210), "POKE·POKE", (110, 210, 255), 70)
    img = floor(img, 640, top=(40, 34, 54), bottom=(16, 14, 24), reflections=[(340, (90, 30, 30), 50), (960, (90, 70, 20), 50), (1580, (20, 60, 90), 50)])
    d = ImageDraw.Draw(img)
    # claw machine
    rr(d, (1540, 470, 1860, 1050), 24, fill=(255, 140, 200))
    rr(d, (1570, 520, 1830, 820), 14, fill=(60, 40, 80))
    rnd = random.Random(43)
    for _ in range(18):
        x, y = rnd.randint(1585, 1800), rnd.randint(700, 790)
        d.ellipse((x, y, x + 34, y + 30), fill=rnd.choice([(255, 200, 220), (180, 230, 255), (255, 240, 160), (200, 255, 200)]))
    d.line((1700, 520, 1700, 640), fill=(220, 220, 220), width=4)
    d.arc((1670, 630, 1730, 690), 0, 180, fill=(220, 220, 220), width=5)
    rr(d, (1590, 850, 1810, 930), 12, fill=(200, 90, 150))
    img = add_glow(img, [("rect", (1540, 470, 1860, 1050), (110, 40, 80))], 50)
    d = ImageDraw.Draw(img)
    for x in (200, 560, 920, 1280):
        rr(d, (x - 130, 860, x + 130, 890), 12, fill=(70, 64, 90))
        d.rectangle((x - 8, 890, x + 8, 1040), fill=(30, 28, 40))
    finish(img, "food_court")


def bar():
    img = vgrad(W, H, [(0, (16, 14, 26)), (1, (8, 8, 14))])
    img = window_wall(img, (1220, 80, 1890, 600), seed=51, plane_at=(80, 0.55), mullions=3)
    d = ImageDraw.Draw(img)
    rr(d, (40, 80, 1160, 620), 10, fill=(40, 26, 20))
    rnd = random.Random(53)
    for row in range(3):
        yb = 250 + row * 150
        d.rectangle((60, yb, 1140, yb + 8), fill=(120, 90, 60))
        x = 80
        while x < 1100:
            bw = rnd.randint(26, 40)
            bh = rnd.randint(70, 120)
            col = rnd.choice([(120, 70, 30), (60, 90, 50), (150, 120, 60), (90, 40, 50), (200, 200, 210)])
            rr(d, (x, yb - bh, x + bw, yb), 8, fill=col)
            d.rectangle((x + bw / 2 - 5, yb - bh - 16, x + bw / 2 + 5, yb - bh), fill=(30, 30, 30))
            x += bw + rnd.randint(8, 18)
    img = add_glow(img, [("rect", (40, 610, 1160, 640), (40, 120, 200)), ("rect", (40, 80, 1160, 620), (50, 30, 10))], 40)
    img = floor(img, 860, top=(30, 22, 22), bottom=(10, 8, 10))
    d = ImageDraw.Draw(img)
    rr(d, (0, 680, 1300, 880), 10, fill=(64, 36, 26))
    d.rectangle((0, 680, 1300, 712), fill=(110, 70, 46))
    for x in (180, 480, 780, 1080):
        d.ellipse((x - 70, 880, x + 70, 920), fill=(30, 22, 20))
        d.rectangle((x - 6, 910, x + 6, 1060), fill=(24, 18, 16))
    img = neon(img, (1330, 612), "RUNWAY BAR", (110, 190, 255), 52)
    finish(img, "bar")


def terrace():
    img = night_sky(W, H, seed=61, horizon=(70, 50, 100))
    d = ImageDraw.Draw(img)
    hy = 640
    d.rectangle((0, hy, W, H), fill=(18, 18, 30))
    for i in range(0, W, 40):
        d.ellipse((i, hy + 20, i + 7, hy + 27), fill=(90, 140, 255))
    for i in range(0, W, 70):
        d.ellipse((i + 20, hy + 70, i + 29, hy + 79), fill=(255, 190, 90))
    plane(d, 1180, hy - 210, 0.35, col=(30, 30, 50))
    img = add_glow(img, [("rect", (0, hy - 20, W, hy + 90), (50, 50, 90)), ("ellipse", (1450, hy - 330, 1550, hy - 270), (90, 20, 20))], 40)
    d = ImageDraw.Draw(img)
    # glass fence + concrete floor
    d.rectangle((0, 760, W, H), fill=(38, 38, 48))
    fence = layer()
    fd = ImageDraw.Draw(fence)
    fd.rectangle((0, 560, W, 780), fill=(170, 200, 230, 40))
    for x in range(0, W, 320):
        fd.rectangle((x, 540, x + 14, 790), fill=(60, 64, 80, 255))
    fd.rectangle((0, 540, W, 556), fill=(70, 74, 90, 255))
    img.alpha_composite(fence)
    d = ImageDraw.Draw(img)
    # heat lamp + ashtray
    d.rectangle((330, 300, 346, 900), fill=(50, 50, 60))
    d.polygon([(250, 300), (430, 300), (380, 250), (300, 250)], fill=(60, 60, 70))
    rr(d, (1500, 790, 1560, 960), 12, fill=(80, 84, 96))
    img = add_glow(img, [("ellipse", (180, 260, 500, 560), (200, 80, 20)), ("ellipse", (150, 700, 560, 1000), (80, 30, 10))], 60)
    img = snow(img, 63, n=2200, size=(1, 4))
    img = sign(img, (60, 40, 560, 110), "SMOKING AREA  ·  OUTDOOR", size=28, fg=(200, 220, 240))
    finish(img, "terrace")


def lounge():
    img = vgrad(W, H, [(0, (18, 28, 34)), (1, (8, 12, 16))])
    img = window_wall(img, (0, 60, W, 600), seed=71, plane_at=(1100, 0.6), mullions=5)
    img = floor(img, 600, top=(40, 40, 44), bottom=(14, 14, 18))
    d = ImageDraw.Draw(img)
    # fireplace
    rr(d, (120, 640, 620, 860), 14, fill=(26, 26, 30))
    rr(d, (160, 690, 580, 820), 10, fill=(16, 14, 14))
    img = add_glow(img, [("ellipse", (200, 720, 540, 840), (255, 140, 40)), ("ellipse", (100, 600, 660, 980), (90, 50, 20))], 40)
    d = ImageDraw.Draw(img)
    for x0 in (760, 1340):
        rr(d, (x0, 800, x0 + 460, 960), 40, fill=(30, 70, 76))
        rr(d, (x0 + 20, 740, x0 + 440, 840), 30, fill=(38, 86, 92))
    # champagne bar
    rr(d, (1500, 600, 1880, 720), 10, fill=(40, 36, 30))
    for i in range(6):
        d.polygon([(1530 + i * 55, 560), (1550 + i * 55, 560), (1544 + i * 55, 600), (1536 + i * 55, 600)], fill=(250, 220, 140))
    img = sign(img, (760, 20, 1160, 90), "AURORA LOUNGE", size=34, fg=(160, 230, 220))
    finish(img, "lounge")


def lounge_cellar():
    """The Aurora Lounge's champagne store: racks to the ceiling, crates, one bulb, cold."""
    img = vgrad(W, H, [(0, (22, 24, 30)), (1, (8, 8, 12))])
    d = ImageDraw.Draw(img)
    rnd = random.Random(83)
    for x0 in (60, 520, 1320):
        rr(d, (x0, 80, x0 + 420, 900), 6, fill=(34, 30, 28))
        for y in range(110, 880, 46):
            d.line((x0 + 10, y + 36, x0 + 410, y + 36), fill=(54, 46, 40), width=4)
            for x in range(x0 + 20, x0 + 400, 34):
                if rnd.random() < 0.85:
                    d.ellipse((x, y + 8, x + 26, y + 34), fill=(24, 40, 28) if rnd.random() < 0.8 else (60, 50, 20))
                    d.ellipse((x + 9, y + 17, x + 17, y + 25), fill=(200, 170, 90))
    for i, (x, y) in enumerate(((980, 760), (1100, 800), (1000, 860), (1150, 880))):
        rr(d, (x, y, x + 200, y + 120), 4, fill=(92, 70, 48), outline=(60, 44, 30), width=3)
        d.text((x + 30, y + 44), "LAURENT & FILS", font=font(18), fill=(40, 28, 18))
    d.line((1060, 0, 1060, 120), fill=(30, 30, 30), width=4)
    d.ellipse((1040, 120, 1080, 160), fill=(255, 230, 170))
    img = add_glow(img, [("ellipse", (760, -100, 1360, 520), (150, 120, 60)), ("ellipse", (900, 600, 1400, 1080), (60, 46, 24))], 80)
    img = floor(img, 900, top=(40, 38, 40), bottom=(14, 14, 16))
    img = sign(img, (1500, 940, 1860, 1010), "STAFF ONLY  ·  8°C", size=26, fg=(200, 220, 240), glow=False)
    finish(img, "lounge_cellar", 0.7)


def popcon():
    """The Pop Con promo booth, closed for the night, with the cosplay curtain at the back."""
    img = vgrad(W, H, [(0, (20, 14, 30)), (1, (8, 6, 14))])
    img = floor(img, 820, top=(40, 30, 50), bottom=(12, 10, 18), reflections=[(960, (160, 60, 140), 300)])
    d = ImageDraw.Draw(img)
    # back wall of the booth + curtain
    rr(d, (360, 140, 1560, 820), 10, fill=(34, 26, 46))
    for x in range(1080, 1500, 30):
        d.rectangle((x, 220, x + 22, 820), fill=(12, 10, 16))
    rr(d, (1140, 360, 1300, 440), 6, fill=(240, 230, 200))
    d.text((1158, 384), "KNOCK!!", font=font(28), fill=(200, 40, 90))
    # cardboard robots and a sword rack
    for x, h in ((440, 420), (620, 360), (800, 460)):
        rr(d, (x, 820 - h, x + 120, 820), 8, fill=(150, 120, 80))
        rr(d, (x + 20, 820 - h - 90, x + 100, 820 - h), 8, fill=(170, 140, 96))
        d.ellipse((x + 34, 820 - h - 64, x + 52, 820 - h - 46), fill=(60, 220, 255))
        d.ellipse((x + 68, 820 - h - 64, x + 86, 820 - h - 46), fill=(60, 220, 255))
    for i in range(6):
        d.line((960 + i * 18, 520, 940 + i * 22, 820), fill=(200, 200, 220), width=8)
    # rope in front
    d.line((200, 900, 1720, 940), fill=(180, 40, 60), width=10)
    img = neon(img, (520, 170), "SEE YOU IN LISBON", (255, 90, 200), 72)
    img = add_glow(img, [("rect", (480, 150, 1460, 270), (140, 30, 110))], 60)
    img = sign(img, (60, 40, 560, 110), "POP CON LISBON  ·  CLOSED", size=26, fg=(255, 160, 220))
    finish(img, "popcon")


def skyline():
    """The new Skyline Lounge, finished but not open: furniture in plastic, one work lamp, the runway."""
    img = vgrad(W, H, [(0, (24, 20, 22)), (1, (8, 7, 9))])
    img = window_wall(img, (700, 80, W, 640), seed=111, plane_at=(1500, 0.5), mullions=4, heavy_snow=True)
    img = floor(img, 640, top=(62, 52, 50), bottom=(20, 16, 16))
    d = ImageDraw.Draw(img)
    # brass bar on the left
    rr(d, (60, 520, 640, 700), 10, fill=(120, 92, 46), outline=(200, 160, 80), width=4)
    rr(d, (60, 700, 640, 900), 6, fill=(40, 32, 30))
    # sofas and armchairs in their plastic
    plastic = layer()
    pd = ImageDraw.Draw(plastic)
    for box in ((760, 760, 1240, 940), (1340, 780, 1600, 940), (1660, 780, 1900, 940)):
        rr(d, box, 40, fill=(70, 50, 44))
        pd.rounded_rectangle((box[0] - 14, box[1] - 30, box[2] + 14, box[3] + 10), 50, fill=(220, 230, 240, 70))
    img.alpha_composite(plastic)
    d = ImageDraw.Draw(img)
    # the work lamp on its tripod
    d.line((420, 360, 360, 520), fill=(40, 40, 40), width=6)
    d.line((420, 360, 480, 520), fill=(40, 40, 40), width=6)
    d.line((420, 200, 420, 360), fill=(40, 40, 40), width=8)
    rr(d, (380, 160, 470, 220), 8, fill=(255, 200, 80))
    img = add_glow(img, [("ellipse", (200, -100, 700, 400), (200, 140, 60)), ("ellipse", (100, 300, 1100, 1080), (70, 46, 20))], 90)
    img = sign(img, (60, 40, 620, 110), "SKYLINE LOUNGE  ·  OPENING MARCH", size=26, fg=(240, 200, 150))
    finish(img, "skyline")


def gate_c30():
    img = vgrad(W, H, [(0, (8, 10, 20)), (1, (4, 5, 10))])
    img = window_wall(img, (0, 80, W, 660), seed=91, plane_at=(1240, 0.4), mullions=8, heavy_snow=True)
    dark = Image.new("RGBA", img.size, (0, 0, 20, 110))
    img.alpha_composite(dark)
    img = floor(img, 660, top=(18, 22, 36), bottom=(6, 6, 12), reflections=[(900, (40, 60, 110), 280)])
    d = ImageDraw.Draw(img)
    seats(d, 880, 100, 900, col=(18, 20, 34))
    seats(d, 1020, 1000, 1880, col=(16, 18, 30), seat=86, h=86, back=74)
    img = sign(img, (1400, 420, 1820, 520), "C30  ·  CLOSED", size=44, fg=(255, 90, 90))
    img = add_glow(img, [("rect", (60, 700, 140, 730), (0, 160, 60))], 20)
    finish(img, "gate_c30", 0.7)


def restroom():
    img = vgrad(W, H, [(0, (200, 210, 214)), (1, (120, 128, 134))])
    d = ImageDraw.Draw(img)
    for y in range(0, 620, 60):
        for x in range(0, W, 60):
            d.rectangle((x + 1, y + 1, x + 59, y + 59), fill=(186, 196, 202))
    rr(d, (200, 120, 1720, 520), 8, fill=(140, 160, 172), outline=(220, 226, 230), width=8)
    d.rectangle((0, 620, W, 760), fill=(230, 232, 234))
    for x in (420, 960, 1500):
        d.ellipse((x - 120, 650, x + 120, 730), fill=(250, 250, 252))
        d.rectangle((x - 10, 590, x + 10, 650), fill=(170, 176, 180))
    img = floor(img, 760, top=(150, 156, 160), bottom=(90, 94, 98))
    finish(img, "restroom", 0.3)


def plane_cabin():
    img = vgrad(W, H, [(0, (20, 22, 46)), (1, (8, 8, 18))])
    d = ImageDraw.Draw(img)
    vx, vy = W / 2, 420
    d.polygon([(0, 0), (W, 0), (vx + 140, vy - 120), (vx - 140, vy - 120)], fill=(36, 38, 60))
    d.polygon([(0, 0), (vx - 140, vy - 120), (vx - 160, vy + 40), (0, 420)], fill=(48, 50, 76))
    d.polygon([(W, 0), (vx + 140, vy - 120), (vx + 160, vy + 40), (W, 420)], fill=(48, 50, 76))
    d.polygon([(560, H), (W - 560, H), (vx + 50, vy + 60), (vx - 50, vy + 60)], fill=(40, 36, 70))
    for i in range(7):
        t = (i / 7) ** 1.6
        s = 1 - t * 0.85
        for side in (-1, 1):
            cx = vx + side * (520 * s + 60)
            y = vy + 60 + 560 * s
            wdt, hh = 440 * s, 420 * s
            rr(d, (cx - wdt / 2, y - hh, cx + wdt / 2, y), int(40 * s) + 2, fill=lerp((34, 40, 90), (18, 18, 36), t))
            rr(d, (cx - wdt / 2 + 10 * s, y - hh - 30 * s, cx + wdt / 2 - 10 * s, y - hh + 80 * s), int(20 * s) + 2, fill=(230, 230, 236) if i % 2 == 0 else (210, 210, 220))
    shapes = [("line", (vx - 140, vy - 116, 0, 4), (60, 70, 160)), ("line", (vx + 140, vy - 116, W, 4), (60, 70, 160))]
    img = add_glow(img, shapes, 20)
    img = sign(img, (vx - 90, vy - 100, vx + 90, vy - 50), "EXIT", size=26, fg=(120, 255, 140))
    finish(img, "plane_cabin")


def plane_lavatory():
    img = vgrad(W, H, [(0, (70, 60, 50)), (1, (30, 26, 24))])
    d = ImageDraw.Draw(img)
    rr(d, (560, 80, 1360, 560), 16, fill=(110, 120, 126), outline=(180, 180, 180), width=8)
    rr(d, (520, 640, 1400, 820), 30, fill=(210, 206, 200))
    d.ellipse((800, 660, 1120, 760), fill=(160, 160, 166))
    img = add_glow(img, [("ellipse", (600, -60, 1320, 260), (160, 120, 60))], 70)
    img = sign(img, (1500, 120, 1820, 200), "OCCUPIED", size=34, fg=(255, 110, 110))
    img = sign(img, (100, 120, 440, 200), "No smoking", size=26, fg=(230, 230, 230), glow=False)
    finish(img, "plane_lavatory")


def arrivals():
    img = vgrad(W, H, [(0, (22, 26, 40)), (1, (12, 12, 20))])
    d = ImageDraw.Draw(img)
    img = ceiling_lights(img, 60, n=8, col=(240, 245, 255))
    img = floor(img, 700, top=(60, 62, 76), bottom=(20, 20, 28), reflections=[(960, (60, 60, 70), 300)])
    d = ImageDraw.Draw(img)
    rr(d, (560, 220, 1360, 700), 20, fill=(30, 34, 50))
    rr(d, (600, 260, 1320, 700), 12, fill=(80, 90, 120))
    d.rectangle((0, 820, W, 860), fill=(170, 170, 180))
    img = sign(img, (560, 100, 1360, 190), "CHEGADAS  ·  ARRIVALS", size=44, fg=(255, 220, 120))
    finish(img, "arrivals")


def _rot(pts, ang, cx, cy):
    c, s = math.cos(ang), math.sin(ang)
    return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in pts]


def plane_top(d, cx, cy, ang, s=1.0, col=(150, 160, 200), snow=False):
    """A parked plane seen from above. ang: the direction the nose points (radians, 0 = right)."""
    k = s
    body = [(46, 0), (40, -6), (-40, -6), (-48, -2), (-48, 2), (-40, 6), (40, 6)]
    wing = [(10, -6), (-8, -52), (-18, -52), (-12, -6), (-12, 6), (-18, 52), (-8, 52), (10, 6)]
    tail = [(-34, -4), (-46, -20), (-50, -20), (-46, -4), (-46, 4), (-50, 20), (-46, 20), (-34, 4)]
    for shape in (wing, tail, body):
        d.polygon(_rot([(x * k, y * k) for x, y in shape], ang, cx, cy), fill=col)
    if snow:
        d.polygon(_rot([(x * k, y * k) for x, y in [(30, -3), (-30, -3), (-30, 3), (30, 3)]], ang, cx, cy), fill=(220, 226, 240))


def _thick(d, a, b, w, fill):
    d.line((a, b), fill=fill, width=w)
    r = w / 2
    for (x, y) in (a, b):
        d.ellipse((x - r, y - r, x + r, y + r), fill=fill)


def map_base():
    """The map screen's floor plan: a fictional Terminal 2 drawn like a real airside map. A round central
    atrium with a winter garden under a glass dome (shops, food, the bar), pier B out to the north-west with the
    smokers' roof terrace, pier C to the south-east (closed for the night), a lounge level above the atrium
    reached by escalator, security below, and the apron, taxiways and runway outside. The right-hand column is
    left free for Klara and the phone."""
    rnd = random.Random(7)
    img = vgrad(W, H, [(0, (13, 16, 30)), (1, (8, 9, 20))])
    d = ImageDraw.Draw(img)

    # --- outside: apron, taxiways, runway ---------------------------------------------------------------
    for x in range(0, 1360, 64):
        d.line((x, 0, x, H), fill=(15, 18, 34))
    for y in range(0, H, 64):
        d.line((0, y, 1360, y), fill=(15, 18, 34))
    d.rectangle((0, 22, 1350, 92), fill=(22, 24, 40))                       # runway 09L/27R
    for x in range(30, 1340, 90):
        d.rectangle((x, 55, x + 46, 59), fill=(200, 200, 215))
    for x in range(14, 80, 12):
        d.rectangle((x, 30, x + 6, 84), fill=(200, 200, 215))                 # threshold stripes
    d.text((100, 64), "09L", font=font(20), fill=(200, 200, 215), anchor="lm")
    d.text((1260, 64), "27R", font=font(20), fill=(200, 200, 215), anchor="lm")
    tw = (150, 128, 40)
    d.line((0, 120, 1350, 120), fill=tw, width=2)                            # parallel taxiway
    for x0 in (120, 640, 1180):
        d.line((x0, 92, x0 + 40, 120), fill=tw, width=2)
    for x, y, t in ((40, 140, "A"), (1320, 140, "A")):
        rr(d, (x - 13, y - 13, x + 13, y + 13), 4, fill=(26, 26, 30), outline=tw, width=2)
        d.text((x, y), t, font=font(16), fill=tw, anchor="mm")
    # control tower
    d.ellipse((1265, 720, 1315, 770), fill=(30, 34, 56), outline=(90, 100, 160), width=3)
    d.ellipse((1283, 738, 1297, 752), fill=(240, 196, 109))
    d.text((1290, 782), "TOWER", font=font(13, bold=False), fill=(90, 100, 160), anchor="mm")

    # --- the terminal's shape (one mask), then glass roof, zone tints, outline ------------------------
    hub = (450, 395, 990, 735)
    pierB = ((600, 480), (250, 270))
    pierC = ((900, 680), (1150, 880))
    bgl, cgl = (250, 270, 88), (1160, 890, 80)
    mask = Image.new("L", (W, H), 0)
    m = ImageDraw.Draw(mask)
    m.ellipse(hub, fill=255)
    _thick(m, *pierB, 118, 255)
    m.ellipse((bgl[0] - bgl[2], bgl[1] - bgl[2], bgl[0] + bgl[2], bgl[1] + bgl[2]), fill=255)   # pier B gate lounge
    _thick(m, *pierC, 112, 255)
    m.ellipse((cgl[0] - cgl[2], cgl[1] - cgl[2], cgl[0] + cgl[2], cgl[1] + cgl[2]), fill=255)   # pier C gate lounge
    rr(m, (250, 590, 500, 690), 40, fill=255)                                 # west wing, quiet zone (library)
    rr(m, (960, 490, 1225, 660), 40, fill=255)                                # east wing, the bar
    rr(m, (640, 720, 800, 820), 20, fill=255)                                 # security hall
    rr(m, (410, 255, 548, 340), 24, fill=255)                                 # roof terrace (pier B)

    floor_col = Image.new("RGBA", (W, H), (34, 38, 70, 255))
    fd = ImageDraw.Draw(floor_col)
    for i in range(-H, W, 26):                                               # glass roof grid
        fd.line((i, 0, i + H, H), fill=(40, 45, 82), width=1)
        fd.line((i + H, 0, i, H), fill=(40, 45, 82), width=1)
    tl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tint = ImageDraw.Draw(tl)
    _thick(tint, *pierB, 118, (80, 200, 190, 24))
    tint.ellipse((bgl[0] - bgl[2], bgl[1] - bgl[2], bgl[0] + bgl[2], bgl[1] + bgl[2]), fill=(80, 200, 190, 24))
    _thick(tint, *pierC, 112, (255, 90, 90, 18))
    tint.ellipse((cgl[0] - cgl[2], cgl[1] - cgl[2], cgl[0] + cgl[2], cgl[1] + cgl[2]), fill=(255, 90, 90, 18))
    tint.ellipse(hub, fill=(242, 196, 109, 26))                              # replaces the piers' ends
    rr(tint, (410, 255, 548, 340), 24, fill=(200, 220, 255, 22))
    floor_col = Image.alpha_composite(floor_col, tl)
    img.paste(floor_col, (0, 0), mask)

    edge = mask.filter(ImageFilter.MaxFilter(7))
    edge = ImageChops.subtract(edge, mask)
    glow = edge.filter(ImageFilter.GaussianBlur(6))
    img.paste(Image.new("RGBA", (W, H), (110, 125, 210, 255)), (0, 0), glow.point(lambda p: int(p * 0.7)))
    img.paste(Image.new("RGBA", (W, H), (120, 135, 225, 255)), (0, 0), edge)
    d = ImageDraw.Draw(img, "RGBA")

    # pier C is closed: hatching and a strip of security tape across its mouth
    hatch = Image.new("L", (W, H), 0)
    hd = ImageDraw.Draw(hatch)
    for i in range(-H, W, 18):
        hd.line((i, 0, i + H, H), fill=90, width=3)
    cmask = Image.new("L", (W, H), 0)
    cm = ImageDraw.Draw(cmask)
    _thick(cm, (950, 720), pierC[1], 112, 255)
    cm.ellipse((cgl[0] - cgl[2], cgl[1] - cgl[2], cgl[0] + cgl[2], cgl[1] + cgl[2]), fill=255)
    hubm = Image.new("L", (W, H), 255)
    ImageDraw.Draw(hubm).ellipse(hub, fill=0)
    img.paste(Image.new("RGBA", (W, H), (8, 8, 16, 255)), (0, 0), ImageChops.multiply(ImageChops.multiply(hatch, cmask), hubm))
    d = ImageDraw.Draw(img, "RGBA")
    tape = _rot([(-70, -7), (70, -7), (70, 7), (-70, 7)], math.atan2(-(pierC[1][0] - pierC[0][0]), pierC[1][1] - pierC[0][1]) + math.pi / 2, 965, 735)
    d.polygon(tape, fill=(240, 200, 40))
    for j in range(-60, 70, 24):
        seg = _rot([(j, -7), (j + 10, -7), (j + 4, 7), (j - 6, 7)], math.atan2(-(pierC[1][0] - pierC[0][0]), pierC[1][1] - pierC[0][1]) + math.pi / 2, 965, 735)
        d.polygon(seg, fill=(20, 20, 20))

    # the walkway ring round the atrium, with shop fronts along it
    for k in range(0, 360, 6):
        a = math.radians(k)
        x, y = 720 + math.cos(a) * 225, 565 + math.sin(a) * 128
        d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(150, 140, 110, 160))
    for k in range(0, 360, 20):
        a0, a1 = math.radians(k + 3), math.radians(k + 17)
        pts = [(720 + math.cos(a) * 262, 565 + math.sin(a) * 160) for a in (a0, a1)] + \
              [(720 + math.cos(a) * 240, 565 + math.sin(a) * 144) for a in (a1, a0)]
        d.polygon(pts, fill=(60, 58, 70, 255), outline=(110, 100, 80, 255))

    # winter garden under the dome in the middle of the atrium
    cx, cy = 720, 565
    img = add_glow(img, [("ellipse", (cx - 70, cy - 46, cx + 70, cy + 46), (30, 90, 60))], 26)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse((cx - 56, cy - 36, cx + 56, cy + 36), fill=(24, 60, 46), outline=(90, 170, 120), width=2)
    for _ in range(40):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(0, 1)
        x, y = cx + math.cos(a) * 46 * r, cy + math.sin(a) * 28 * r
        s = rnd.randint(5, 10)
        d.ellipse((x - s, y - s, x + s, y + s), fill=(50 + rnd.randint(0, 40), 120 + rnd.randint(0, 60), 80, 200))
    d.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=(240, 196, 109))
    d.text((cx, cy + 50), "WINTER GARDEN", font=font(13, bold=False), fill=(110, 190, 140), anchor="mm")

    # parked planes and jet bridges: pier B (busy), the far end of pier C (one plane, snowed in)
    ax, ay = pierB[0]
    bx, by = pierB[1]
    L = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / L, (by - ay) / L
    nx, ny = -uy, ux
    stands = []
    for t, side, gate in ((0.35, -1, "B10"), (0.65, -1, "B11"), (0.82, 1, "B14")):
        px, py = ax + ux * L * t, ay + uy * L * t
        stands.append((px + nx * side * 62, py + ny * side * 62, px + nx * side * 138, py + ny * side * 138, gate))
    for ang_deg, gate in ((180, "B12"), (140, "B13"), (225, "B15")):
        a = math.radians(ang_deg)
        stands.append((bgl[0] + math.cos(a) * 86, bgl[1] + math.sin(a) * 86, bgl[0] + math.cos(a) * 166, bgl[1] + math.sin(a) * 166, gate))
    for x0, y0, x1, y1, gate in stands:
        ex, ey = x1 + (x1 - x0) * 0.75, y1 + (y1 - y0) * 0.75
        d.line((x0, y0, ex, ey), fill=(150, 128, 40, 255), width=2)          # stand lead-in line
        d.line((x0, y0, x1 - (x1 - x0) * 0.42, y1 - (y1 - y0) * 0.42), fill=(150, 160, 205), width=6)
        ang = math.atan2(y0 - y1, x0 - x1)
        plane_top(d, x1, y1, ang, 0.9, col=(170, 178, 215) if gate != "B12" else (242, 214, 150))
        lx, ly = x0 + (x1 - x0) * 0.25 - math.sin(ang) * 24, y0 + (y1 - y0) * 0.25 + math.cos(ang) * 24
        d.text((lx, ly), gate, font=font(14), fill=(120, 210, 200) if gate != "B12" else GOLD, anchor="mm")
        if gate == "B12":
            d.text((x1, y1 + 62), "AW 318", font=font(13), fill=GOLD, anchor="mm")
    a = math.radians(0)
    x0, y0 = cgl[0] + math.cos(a) * 78, cgl[1] + math.sin(a) * 78
    x1, y1 = cgl[0] + math.cos(a) * 140, cgl[1] + math.sin(a) * 140
    d.line((x0, y0, x1 - (x1 - x0) * 0.42, y1 - (y1 - y0) * 0.42), fill=(70, 74, 100), width=6)
    plane_top(d, x1, y1, a + math.pi, 0.9, col=(70, 76, 104), snow=True)

    # level 2: the lounges, on a mezzanine above the atrium, reached by escalator
    lv = (860, 150, 1335, 400)
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((lv[0] + 14, lv[1] + 18, lv[2] + 14, lv[3] + 18), 34, fill=(0, 0, 0, 150))
    img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(img, "RGBA")
    rr(d, lv, 34, fill=(44, 36, 78), outline=(170, 140, 240), width=3)
    for i in range(lv[0] + 20, lv[2] - 10, 22):
        d.line((i, lv[1] + 6, i - 30, lv[3] - 6), fill=(52, 42, 90), width=1)
    rr(d, lv, 34, fill=None, outline=(170, 140, 240), width=3)
    d.text((lv[0] + 26, lv[1] + 8), "LEVEL 2  ·  LOUNGES", font=font(16), fill=(190, 165, 250))
    # escalator from the atrium up to level 2
    for k in range(7):
        y = 420 - k * 6
        x = 900 + k * 7
        d.line((x, y, x + 24, y), fill=(190, 165, 250), width=3)
    d.polygon([(944, 438), (952, 424), (960, 438)], fill=(190, 165, 250))
    d.text((966, 431), "escalator", font=font(13, bold=False), fill=(190, 165, 250), anchor="lm")

    # security below the atrium, and the way in from landside
    d.text((720, 800), "SECURITY", font=font(15), fill=(150, 160, 210), anchor="mm")
    d.line((720, 860, 720, 826), fill=(150, 160, 210), width=3)
    d.polygon([(712, 830), (728, 830), (720, 818)], fill=(150, 160, 210))
    d.text((720, 876), "from check-in, landside", font=font(13, bold=False), fill=(100, 110, 160), anchor="mm")

    # labels for the parts of the building
    for txt, xy, col in (("PIER B", (425, 380), (120, 210, 200)), ("THE ATRIUM", (720, 380), (242, 196, 109)),
                         ("PIER C  ·  CLOSED FOR THE NIGHT", (900, 925), (230, 120, 110))):
        d.text(xy, txt, font=font(15), fill=col, anchor="mm")

    # snow on the apron, never on the building
    flakes = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fdraw = ImageDraw.Draw(flakes)
    for _ in range(700):
        x, y = rnd.randint(0, 1350), rnd.randint(0, H)
        s = rnd.choice((1, 1, 2, 2, 3))
        fdraw.ellipse((x, y, x + s, y + s), fill=(230, 236, 255, rnd.randint(60, 170)))
    inv = mask.point(lambda p: 255 - p)
    img.paste(flakes, (0, 0), ImageChops.multiply(flakes.split()[3], inv))
    d = ImageDraw.Draw(img, "RGBA")

    # compass and title, bottom right of the map area
    d.text((1400, 990), "TERMINAL 2  ·  AIRSIDE  ·  DEPARTURES", font=font(18), fill=(110, 120, 180))
    ccx, ccy = 1300, 470
    d.ellipse((ccx - 26, ccy - 26, ccx + 26, ccy + 26), outline=(110, 120, 180), width=2)
    d.polygon([(ccx, ccy - 22), (ccx + 7, ccy), (ccx, ccy - 4), (ccx - 7, ccy)], fill=GOLD)
    d.polygon([(ccx, ccy + 22), (ccx + 7, ccy), (ccx, ccy + 4), (ccx - 7, ccy)], fill=(110, 120, 180))
    d.text((ccx, ccy - 38), "N", font=font(14), fill=(110, 120, 180), anchor="mm")

    # the right-hand column: a quiet strip for Klara and the phone
    col = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(col).rectangle((1350, 0, W, H), fill=(6, 7, 16, 170))
    img = Image.alpha_composite(img, col)
    d = ImageDraw.Draw(img, "RGBA")
    d.line((1350, 0, 1350, H), fill=(40, 46, 90), width=2)
    # map key, bottom of the right-hand column
    kx, ky = 1400, 760
    d.text((kx, ky), "MAP KEY", font=font(17), fill=(150, 160, 210))
    plane_top(d, kx + 22, ky + 50, 0, 0.4, col=(242, 214, 150))
    d.text((kx + 56, ky + 50), "AW 318 to Lisbon, gate B12", font=font(16, bold=False), fill=(190, 196, 225), anchor="lm")
    hb = Image.new("L", (40, 22), 0)
    hdk = ImageDraw.Draw(hb)
    for i in range(-22, 40, 7):
        hdk.line((i, 0, i + 22, 22), fill=255, width=2)
    rr(d, (kx + 2, ky + 78, kx + 42, ky + 100), 6, fill=(40, 30, 44))
    img.paste(Image.new("RGBA", (40, 22), (110, 60, 70, 255)), (kx + 2, ky + 78), hb)
    d = ImageDraw.Draw(img, "RGBA")
    d.text((kx + 56, ky + 89), "Closed for the night", font=font(16, bold=False), fill=(190, 196, 225), anchor="lm")
    rr(d, (kx + 2, ky + 114, kx + 42, ky + 136), 6, fill=(44, 36, 78), outline=(170, 140, 240), width=2)
    d.text((kx + 56, ky + 125), "Level 2, up the escalator", font=font(16, bold=False), fill=(190, 196, 225), anchor="lm")
    for k in range(5):
        d.ellipse((kx + 6 + k * 8, ky + 157, kx + 10 + k * 8, ky + 161), fill=(150, 140, 110))
    d.text((kx + 56, ky + 160), "Going anywhere: 3 min", font=font(16, bold=False), fill=(190, 196, 225), anchor="lm")

    MAP.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(MAP / "map_base.png")
    print("map_base")


if __name__ == "__main__":
    gate_b12()
    gate_b12(fireworks=True, name="title")
    florist()
    newsstand()
    transit()
    cafe()
    library()
    duty_free()
    food_court()
    bar()
    terrace()
    lounge()
    lounge_cellar()
    popcon()
    skyline()
    gate_c30()
    restroom()
    plane_cabin()
    plane_lavatory()
    arrivals()
    klara_flat()
    map_base()
