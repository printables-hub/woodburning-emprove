#!/usr/bin/env python3
"""Clean the Nano Banana images and check that they will print well in black & white.

    python3 tools/clean.py            clean every inbox/Dxx.png|jpg|webp -> designs/Dxx.png, print a report
    python3 tools/clean.py D07        clean only these ids
    python3 tools/clean.py --sheet    also write redesign/contact-sheet.jpg of all cleaned designs

Cleaning = crop to the artwork, longest side 3000 px (10 in at 300 DPI), pure black and white (no grey).
Check  = REJECTED if the design is too dark (the old book's problem) or only a bare outline.
Same method as tools/pyro.py in the 1000 Woodburning Templates repo. Needs Pillow and numpy.
"""
import argparse
import csv
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent.parent
INBOX = ROOT / "inbox"
OUT = ROOT / "designs"
CSV = ROOT / "redesign" / "designs.csv"
LONG = 3000                      # px, longest side of a cleaned design
BLACK_MIN, BLACK_MAX = 6.0, 25.0 # % black inside the artwork box (old book: 47-66 %)
MIN_MARKS = 80                   # separate dots/strokes: fewer means a bare outline drawing
EXTS = (".png", ".jpg", ".jpeg", ".webp")


def content_bbox(gray, white_level=235):
    ys, xs = np.nonzero(np.asarray(gray) < white_level)
    if len(xs) == 0:
        return None
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def count_marks(bw):
    """Number of separate black pieces, measured at 1000 px longest side."""
    im = bw.copy()
    sc = 1000 / max(im.size)
    im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))))
    a = np.asarray(im) < 128
    h, w = a.shape
    seen = np.zeros_like(a)
    pieces = 0
    for y, x in np.argwhere(a):
        if seen[y, x]:
            continue
        pieces += 1
        stack = [(y, x)]
        seen[y, x] = True
        while stack:
            cy, cx = stack.pop()
            for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                if 0 <= ny < h and 0 <= nx < w and a[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    stack.append((ny, nx))
    return pieces


def clean(src, dst, threshold=150):
    img = Image.open(src)
    if img.mode in ("RGBA", "LA", "P") or "transparency" in img.info:
        img = img.convert("RGBA")
        bg = Image.new("RGBA", img.size, (255, 255, 255, 255))
        img = Image.alpha_composite(bg, img)
    rgb = np.asarray(img.convert("RGB")).astype(int)
    colourful = 100.0 * ((rgb.max(axis=2) - rgb.min(axis=2)) > 40).mean()
    gray = ImageOps.autocontrast(img.convert("L"), cutoff=0.5)
    box = content_bbox(gray)
    if box is None:
        return "REJECTED", "image is completely white", 0, 0
    gray = gray.crop(box)
    scale = LONG / max(gray.size)
    size = (max(1, round(gray.width * scale)), max(1, round(gray.height * scale)))
    big = gray.resize(size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(radius=max(0.6, scale / 3)))
    bw = big.point(lambda v: 255 if v >= threshold else 0, mode="L")
    dst.parent.mkdir(parents=True, exist_ok=True)
    bw.convert("1").save(dst, dpi=(300, 300), optimize=True)
    black = 100.0 * (np.asarray(bw) == 0).mean()
    marks = count_marks(bw)
    problems = []
    if black > BLACK_MAX:
        problems.append(f"TOO DARK ({black:.0f}% black, max {BLACK_MAX:.0f}%): regenerate lighter")
    if black < BLACK_MIN:
        problems.append(f"too faint ({black:.1f}% black, needs {BLACK_MIN:.0f}%+): regenerate with bolder lines")
    if marks < MIN_MARKS:
        problems.append(f"bare outline ({marks} marks, needs {MIN_MARKS}+): ask for stippled shading")
    if colourful > 5:
        problems.append(f"the original had colour ({colourful:.0f}% coloured pixels): check it has no wood background")
    return ("OK" if not problems else "REJECTED"), "; ".join(problems), black, marks


def contact_sheet(ids, out, cols=6, t=300):
    files = [OUT / f"{i}.png" for i in ids if (OUT / f"{i}.png").exists()]
    if not files:
        return
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("L", (cols * t, rows * (t + 24)), 255)
    d = ImageDraw.Draw(sheet)
    for n, f in enumerate(files):
        im = Image.open(f).convert("L")
        im.thumbnail((t - 12, t - 12))
        x, y = (n % cols) * t, (n // cols) * (t + 24)
        sheet.paste(im, (x + (t - im.width) // 2, y + 22))
        d.text((x + 6, y + 4), f.stem, fill=0)
    sheet.save(out, quality=85)
    print(f"contact sheet: {out.relative_to(ROOT)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="*", help="only these ids, e.g. D01 D07")
    ap.add_argument("--threshold", type=int, default=150, help="0-255, higher keeps more fine lines (default 150)")
    ap.add_argument("--sheet", action="store_true", help="write redesign/contact-sheet.jpg")
    a = ap.parse_args()
    rows = {r["id"]: r for r in csv.DictReader(open(CSV, newline="", encoding="utf-8"))}
    wanted = [i.upper() for i in a.ids] or list(rows)
    done, bad, missing = 0, 0, []
    for did in wanted:
        src = next((INBOX / f"{did}{e}" for e in EXTS if (INBOX / f"{did}{e}").exists()), None)
        if src is None:
            missing.append(did)
            continue
        status, why, black, marks = clean(src, OUT / f"{did}.png", a.threshold)
        title = rows.get(did, {}).get("title", "?")
        print(f"{status:8} {did} {title:28} black {black:4.1f}%  marks {marks:4}  {why}")
        done += status == "OK"
        bad += status != "OK"
    print(f"\nOK: {done}   REJECTED: {bad}   not uploaded yet: {len(missing)}")
    if a.sheet:
        contact_sheet(list(rows), ROOT / "redesign" / "contact-sheet.jpg")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
