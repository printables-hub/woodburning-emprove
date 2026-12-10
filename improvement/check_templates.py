#!/usr/bin/env python3
"""Check regenerated template images before they go into the book.

Usage:
    python3 check_templates.py <folder-or-images...> [--art-inches 7.5]

For every image it reports:
  px     - shortest side in pixels
  dpi    - effective print resolution at --art-inches wide (KDP wants 300)
  ink    - share of the page that is dark (shaded patterns should be under ~32%)
  solid  - share of the page covered by big solid-black blobs (should be ~0)
  sepia  - average colour saturation (line art should be ~0, i.e. pure grey/black)

Anything that fails is marked with a reason so you know to regenerate it.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

INK_MAX = 0.32      # shaded pyrography patterns (stipple + hatching); above this it prints too dark to trace
SOLID_MAX = 0.03    # big black areas are what reviewers call "too dark"
SEPIA_MAX = 0.06    # brown/sepia tint means it is a "finished burn", not a pattern
DPI_MIN = 300


def check(path: Path, art_inches: float):
    im = Image.open(path)
    rgb = np.asarray(im.convert("RGB"), dtype=np.float32) / 255.0
    gray = np.asarray(im.convert("L"), dtype=np.float32) / 255.0

    short_px = min(im.size)
    dpi = short_px / art_inches

    dark = gray < 0.4
    ink = dark.mean()

    # solid black = 16x16 tiles that are >90% dark
    t = 16
    h, w = dark.shape
    tiles = dark[: h - h % t, : w - w % t].reshape(h // t, t, w // t, t).mean(axis=(1, 3))
    solid = (tiles > 0.9).mean()

    mx, mn = rgb.max(axis=2), rgb.min(axis=2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0).mean()

    problems = []
    if dpi < DPI_MIN:
        problems.append(f"low-res (need {int(DPI_MIN * art_inches)}px)")
    if ink > INK_MAX:
        problems.append("too much ink")
    if solid > SOLID_MAX:
        problems.append("solid black areas")
    if sat > SEPIA_MAX:
        problems.append("coloured/sepia")
    return short_px, dpi, ink, solid, sat, problems


def main(argv):
    art_inches = 7.5
    if "--art-inches" in argv:
        i = argv.index("--art-inches")
        art_inches = float(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    files = []
    for a in argv:
        p = Path(a)
        if p.is_dir():
            files += sorted(f for f in p.iterdir() if f.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"})
        else:
            files.append(p)
    if not files:
        print(__doc__)
        return 1

    bad = 0
    print(f"{'file':<48} {'px':>5} {'dpi':>4} {'ink':>5} {'solid':>5} {'sepia':>5}  verdict")
    for f in files:
        px, dpi, ink, solid, sat, problems = check(f, art_inches)
        verdict = "OK" if not problems else "FIX: " + ", ".join(problems)
        bad += bool(problems)
        print(f"{f.name[:48]:<48} {px:>5} {dpi:>4.0f} {ink:>5.2f} {solid:>5.2f} {sat:>5.2f}  {verdict}")
    print(f"\n{len(files) - bad}/{len(files)} ready for print")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
