#!/usr/bin/env python3
"""Build the new KDP interior: each old design on the front, its new black & white version on the back.

    python3 tools/build_interior.py --new <zip> [<more zips> ...] --out <interior.pdf>

Inputs:
  redesign/book-designs.zip   old designs from the book (square cuts)
  redesign/new-images.csv     which new image goes behind which old page
  --new                       one or more zips with the new images (from the GitHub release)
  redesign/qr-code.png        QR code for the last page

Page: 8.75 x 11.25 in = 8.5 x 11 in trim + 0.125 in bleed on every side.
Frame: a slim black band along every page edge (runs into the bleed, about 2 mm visible after trimming).
Designs sit inside KDP's safe area (0.5 in gutter, 0.375 in outside, top and bottom), at the same place
on the front and the back of each sheet. No text, so no fonts to embed.
"""
import argparse
import csv
import io
import re
import tempfile
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image
from pypdf import PdfReader, PdfWriter
from reportlab import rl_config
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent.parent
PW, PH = 8.75 * inch, 11.25 * inch
BLEED = 0.125 * inch
FRAME = BLEED + 0.08 * inch            # band width from the page edge: bleed + about 2 mm visible
GUTTER, OUTSIDE, TOPBOT = 0.5 * inch, 0.375 * inch, 0.375 * inch
DESIGN = 7.25 * inch                   # printed size of each design (square box)
QR_SIZE = 5.16 * inch                  # same size as in the old book
JPEG_Q = 92                            # visually lossless, keeps the PDF well under 100 MB
# reportlab always declares a default font; use an embedded one so KDP sees no unembedded fonts
pdfmetrics.registerFont(TTFont("DejaVu", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
rl_config.useA85 = 0                   # plain binary image streams (ASCII85 makes every image 25 % bigger)


def strip_metadata(src, dst):
    """Rewrite the PDF without any metadata: no document info (title, author, producer, dates), no XMP."""
    w = PdfWriter(clone_from=PdfReader(src))
    w.metadata = None
    if "/Metadata" in w._root_object:
        del w._root_object["/Metadata"]
    with open(dst, "wb") as fh:
        w.write(fh)


def art_box(img, dark=200, trim=0.001):
    """Box around the real artwork: dark pixels only, ignoring the outermost 0.1 % (faint specks, JPEG noise)."""
    g = np.asarray(img.convert("L"))
    ys, xs = np.nonzero(g < dark)
    x0, x1 = np.quantile(xs, [trim, 1 - trim])
    y0, y1 = np.quantile(ys, [trim, 1 - trim])
    return x0, y0, x1 + 1, y1 + 1


def square_crop(img, margin=0.02):
    """Centre the artwork on a white square with a small margin, so the front and back line up exactly."""
    x0, y0, x1, y1 = art_box(img)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    side = round(max(x1 - x0, y1 - y0) * (1 + 2 * margin))
    left, top = round(cx - side / 2), round(cy - side / 2)
    sq = Image.new(img.mode, (side, side), "white" if img.mode == "RGB" else 255)
    sq.paste(img.crop((max(0, left), max(0, top), min(img.width, left + side), min(img.height, top + side))),
             (max(0, -left), max(0, -top)))
    return sq


def frame(c):
    c.setFillColorRGB(0, 0, 0)
    c.rect(0, 0, PW, FRAME, stroke=0, fill=1)
    c.rect(0, PH - FRAME, PW, FRAME, stroke=0, fill=1)
    c.rect(0, 0, FRAME, PH, stroke=0, fill=1)
    c.rect(PW - FRAME, 0, FRAME, PH, stroke=0, fill=1)


def box_centre(page_no):
    """Centre of the safe area; the gutter is on the left of right-hand (odd) pages."""
    left = BLEED + (GUTTER if page_no % 2 else OUTSIDE)
    right = PW - BLEED - (OUTSIDE if page_no % 2 else GUTTER)
    return (left + right) / 2, PH / 2


def place(c, path, page_no, size):
    cx, cy = box_centre(page_no)
    c.drawImage(str(path), cx - size / 2, cy - size / 2, size, size)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--new", required=True, nargs="+", help="zip(s) with the new black & white images")
    ap.add_argument("--old", default=str(ROOT / "redesign" / "book-designs.zip"))
    ap.add_argument("--map", default=str(ROOT / "redesign" / "new-images.csv"))
    ap.add_argument("--qr", default=str(ROOT / "redesign" / "qr-code.png"))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    old_zip = zipfile.ZipFile(a.old)
    new_files = {}
    for z in a.new:
        zf = zipfile.ZipFile(z)
        for n in zf.namelist():
            new_files.setdefault(n, zf)
    old_by_page = {int(m.group(1)): n for n in old_zip.namelist() if (m := re.search(r"page-(\d+)_", n))}
    rows = list(csv.DictReader(open(a.map, encoding="utf-8")))
    tmp = Path(tempfile.mkdtemp())
    raw_pdf = tmp / "raw.pdf"
    c = canvas.Canvas(str(raw_pdf), pagesize=(PW, PH), initialFontName="DejaVu", initialFontSize=10)
    page, missing = 1, []
    for r in rows:
        p = int(r["old_page"])
        # front: the old design, unchanged pixels, saved as high-quality JPEG
        old = square_crop(Image.open(io.BytesIO(old_zip.read(old_by_page[p]))).convert("RGB"))
        f_old = tmp / f"old-{p:03d}.jpg"
        old.save(f_old, quality=JPEG_Q)
        frame(c)
        place(c, f_old, page, DESIGN)
        c.showPage(); page += 1
        # back: the new black & white version (or an empty framed page until it exists)
        frame(c)
        if r["new_image"]:
            new = square_crop(Image.open(io.BytesIO(new_files[r["new_image"]].read(r["new_image"]))).convert("L"))
            f_new = tmp / f"new-{p:03d}.jpg"
            new.save(f_new, quality=JPEG_Q)
            place(c, f_new, page, DESIGN)
        else:
            missing.append(f"{p} {r['title']}")
        c.showPage(); page += 1
    # last page: QR code (sharp module edges)
    qr = Image.open(a.qr).convert("L")
    qr = qr.resize((qr.width * 4, qr.height * 4), Image.NEAREST)
    f_qr = tmp / "qr.png"
    qr.save(f_qr)
    frame(c)
    place(c, f_qr, page, QR_SIZE)
    c.showPage()
    c.save()
    strip_metadata(raw_pdf, a.out)
    print(f"wrote {a.out}: {page} pages, {len(rows) - len(missing)} backs with new designs, {len(missing)} empty backs")
    if missing:
        print("empty backs (no new image yet): " + ", ".join(missing))


if __name__ == "__main__":
    main()
