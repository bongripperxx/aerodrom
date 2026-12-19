#!/usr/bin/env python3
"""Turn Higgsfield masters (2720 x 1536 PNG) into the game's backgrounds.

    python3 tools/convert_backgrounds.py <folder of masters> [<out folder>]   (needs Pillow)

Each master <name>.png becomes <name>.webp: cut to exactly 16:9 (centred), 1920 x 1080, WebP quality 90.
A wide master of a place with three shots also gives <name>_mid.webp: the wide picture cropped 1.45x, with the
horizon kept 42% down (EYE_LINE in game/systems/shots.rpy), so the cut from wide to mid looks like a zoom.
MID_X moves that crop sideways where the middle would cut a sign in half.
Out folder defaults to game/images/bg/.
"""
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SINGLE = {"bg_restroom", "bg_florist", "bg_newsstand", "bg_transit", "bg_title"}
MID_ZOOM, EYE_LINE = 1.45, 0.42
MID_X = {"bg_gate_b12": 0.40, "bg_bar": 0.35, "bg_lounge": 0.65, "bg_food_court": 0.45, "bg_klara_flat": 0.45}


def to_16_9(im):
    w, h = im.size
    nh = round(w * 9 / 16)
    top = (h - nh) // 2
    return im.crop((0, top, w, top + nh))


def save(im, path):
    im.resize((1920, 1080), Image.LANCZOS).save(path, quality=90, method=6)
    print(path.name)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "game" / "images" / "bg"
    out.mkdir(parents=True, exist_ok=True)
    for png in sorted(src.glob("bg_*.png")):
        name = png.stem
        if name.endswith("_mid"):
            continue
        im = to_16_9(Image.open(png).convert("RGB"))
        save(im, out / (name + ".webp"))
        if name.endswith("_close") or name in SINGLE:
            continue
        w, h = im.size
        cw, ch = w / MID_ZOOM, h / MID_ZOOM
        left = max(0, min(w - cw, MID_X.get(name, 0.5) * w - cw / 2))
        top = EYE_LINE * (h - ch)
        save(im.crop((round(left), round(top), round(left + cw), round(top + ch))), out / (name + "_mid.webp"))


if __name__ == "__main__":
    main()
