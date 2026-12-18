#!/usr/bin/env python3
"""Draw the dialogue box pieces into game/gui/: the text box, the name tag and the
choice buttons. Colours: the night navy and champagne gold of the menus.

    /usr/bin/python3 tools/make_ui.py      (needs Pillow)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

GUI = Path(__file__).resolve().parent.parent / "game" / "gui"
NAVY = (11, 14, 34)
PINK = (242, 196, 109)  # champagne gold (Layover)
SS = 4  # supersampling for smooth rounded edges


def textbox():
    """1920x300: navy that fades in from the top, with a thin pink line across."""
    w, h = 1920, 300
    img = Image.new("RGBA", (w, h))
    px = img.load()
    for y in range(h):
        t = y / (h - 1)
        a = 0 if t < 0.08 else min(1.0, (t - 0.08) / 0.30)
        alpha = int(255 * (0.18 + 0.70 * a) * min(1.0, t / 0.08 if t < 0.08 else 1.0))
        for x in range(w):
            px[x, y] = (*NAVY, alpha)
    line = Image.new("RGBA", (w, 2))
    lp = line.load()
    for x in range(w):
        d = abs(x - w * 0.42) / (w * 0.55)
        a = max(0.0, 1.0 - d ** 1.6)
        for y in range(2):
            lp[x, y] = (*PINK, int(200 * a))
    img.alpha_composite(line, (0, 46))
    img.save(GUI / "textbox.png")


def rounded(w, h, r, fill, outline=None, width=0):
    big = Image.new("RGBA", (w * SS, h * SS))
    d = ImageDraw.Draw(big)
    d.rounded_rectangle((0, 0, w * SS - 1, h * SS - 1), r * SS, fill=fill,
                        outline=outline, width=width * SS)
    return big.resize((w, h), Image.LANCZOS)


def namebox():
    """A white pill; each character tints it with their colour (TintMatrix)."""
    rounded(120, 56, 28, (255, 255, 255, 240)).save(GUI / "namebox.png")


def choices():
    """Idle: dark glass with a faint edge. Hover: pink edge with a soft glow."""
    w, h, r = 1100, 84, 24
    (GUI / "button").mkdir(exist_ok=True)
    idle = rounded(w, h, r, (*NAVY, 205), outline=(255, 255, 255, 46), width=2)
    pad = 24
    hover = Image.new("RGBA", (w + 2 * pad, h + 2 * pad))
    glow = rounded(w, h, r, (*PINK, 150))
    hover.alpha_composite(glow, (pad, pad))
    hover = hover.filter(ImageFilter.GaussianBlur(10))
    hover.alpha_composite(rounded(w, h, r, (30, 26, 22, 235), outline=(*PINK, 255), width=3), (pad, pad))
    hover = hover.crop((pad - 12, pad - 12, pad + w + 12, pad + h + 12))
    idle_full = Image.new("RGBA", hover.size)
    idle_full.alpha_composite(idle, (12, 12))
    idle_full.save(GUI / "button" / "choice_idle_background.png")
    hover.save(GUI / "button" / "choice_hover_background.png")


def frames():
    """frame.png: dark glass with a pink edge (confirm boxes, the route panel).
    notify.png, skip.png, caption.png: a dark pill with a pink bar on the left."""
    rounded(900, 375, 22, (*NAVY, 238), outline=(*PINK, 170), width=2).save(GUI / "frame.png")
    for name, w in (("notify.png", 600), ("skip.png", 360), ("caption.png", 600)):
        img = rounded(w, 64, 14, (*NAVY, 225))
        img.alpha_composite(rounded(6, 40, 3, (*PINK, 255)), (12, 12))
        img.save(GUI / name)


def slots():
    """Save and load slots: a glass card; under the mouse, a pink edge."""
    w, h = 414, 309
    rounded(w, h, 18, (*NAVY, 150), outline=(255, 255, 255, 40), width=2).save(GUI / "button" / "slot_idle_background.png")
    rounded(w, h, 18, (44, 38, 30, 210), outline=(*PINK, 255), width=3).save(GUI / "button" / "slot_hover_background.png")


def toggles():
    """Check and radio marks in Preferences: an outline, filled pink when on."""
    for kind in ("check", "radio"):
        for on in (False, True):
            img = Image.new("RGBA", (27 * SS, 49 * SS))
            d = ImageDraw.Draw(img)
            box = (3 * SS, 15 * SS, 21 * SS, 33 * SS)
            r = 9 * SS if kind == "radio" else 5 * SS
            if on:
                d.rounded_rectangle(box, r, fill=(*PINK, 255))
            else:
                d.rounded_rectangle(box, r, outline=(154, 160, 189, 255), width=2 * SS)
            name = "%s_%sforeground.png" % (kind, "selected_" if on else "")
            img.resize((27, 49), Image.LANCZOS).save(GUI / "button" / name)


def track(w, h, thick, color):
    """A thin rounded line across the middle of a w x h image (vertical when h > w)."""
    img = Image.new("RGBA", (w, h))
    if w >= h:
        img.alpha_composite(rounded(w, thick, thick // 2, color), (0, (h - thick) // 2))
    else:
        img.alpha_composite(rounded(thick, h, thick // 2, color), ((w - thick) // 2, 0))
    return img


def bars():
    """Sliders and bars: a thin dark track, the filled part and the thumb in pink."""
    dark, dark_hover = (60, 66, 110, 255), (86, 80, 130, 255)
    pink, pink_hover = (*PINK, 255), (255, 226, 168, 255)
    track(525, 38, 8, pink).save(GUI / "bar" / "left.png")
    track(525, 38, 8, dark).save(GUI / "bar" / "right.png")
    track(38, 525, 8, pink).save(GUI / "bar" / "bottom.png")
    track(38, 525, 8, dark).save(GUI / "bar" / "top.png")
    for prefix, tcol, thumb in (("idle", dark, pink), ("hover", dark_hover, pink_hover)):
        track(525, 38, 8, tcol).save(GUI / "slider" / ("horizontal_%s_bar.png" % prefix))
        track(38, 525, 8, tcol).save(GUI / "slider" / ("vertical_%s_bar.png" % prefix))
        th = Image.new("RGBA", (15, 38))
        th.alpha_composite(rounded(13, 30, 6, thumb), (1, 4))
        th.save(GUI / "slider" / ("horizontal_%s_thumb.png" % prefix))
        tv = Image.new("RGBA", (38, 15))
        tv.alpha_composite(rounded(30, 13, 6, thumb), (4, 1))
        tv.save(GUI / "slider" / ("vertical_%s_thumb.png" % prefix))
        track(1050, 18, 6, (60, 66, 110, 160)).save(GUI / "scrollbar" / ("horizontal_%s_bar.png" % prefix))
        track(18, 1050, 6, (60, 66, 110, 160)).save(GUI / "scrollbar" / ("vertical_%s_bar.png" % prefix))
        track(1050, 18, 10, thumb).save(GUI / "scrollbar" / ("horizontal_%s_thumb.png" % prefix))
        track(18, 1050, 10, thumb).save(GUI / "scrollbar" / ("vertical_%s_thumb.png" % prefix))


def handset():
    """The phone (game/systems/handset.rpy): body, screen, bubbles, chips, the notification, the island, the
    home bar and a white circle for the contact pictures. All 9-slice, so the screens can size them."""
    out = GUI / "handset"
    out.mkdir(parents=True, exist_ok=True)
    body = rounded(200, 200, 72, (12, 13, 24, 255), outline=(70, 72, 96, 255), width=2)
    shadow = Image.new("RGBA", (240, 240))
    shadow.alpha_composite(rounded(200, 200, 72, (0, 0, 0, 150)), (20, 26))
    shadow = shadow.filter(ImageFilter.GaussianBlur(12))
    shadow.alpha_composite(body, (20, 20))
    shadow.save(out / "body.png")
    rounded(160, 160, 54, (246, 243, 236, 255)).save(out / "screen.png")
    rounded(60, 60, 22, (233, 229, 220, 255)).save(out / "bubble_in.png")
    rounded(60, 60, 22, (43, 47, 74, 255)).save(out / "bubble_out.png")
    rounded(60, 60, 20, (244, 234, 216, 255)).save(out / "chip.png")
    rounded(60, 60, 20, (255, 226, 168, 255)).save(out / "chip_hover.png")
    rounded(60, 60, 20, (230, 232, 240, 255)).save(out / "tab.png")
    rounded(120, 120, 34, (246, 243, 236, 246)).save(out / "banner.png")
    rounded(120, 120, 34, (255, 240, 214, 250)).save(out / "banner_hover.png")
    rounded(150, 34, 17, (12, 13, 24, 255)).save(out / "island.png")
    rounded(150, 6, 3, (40, 40, 52, 255)).save(out / "homebar.png")
    rounded(64, 64, 32, (255, 255, 255, 255)).save(out / "avatar.png")
    rounded(300, 52, 26, (255, 255, 255, 255), outline=(220, 214, 202, 255), width=2).save(out / "input.png")


if __name__ == "__main__":
    textbox()
    namebox()
    choices()
    frames()
    slots()
    toggles()
    bars()
    handset()
    print("drew the text box, name tag, choices, frames, slots, toggles, bars and the phone in game/gui/")
