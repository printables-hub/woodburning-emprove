#!/usr/bin/env python3
"""Build the full KDP interior (8.5 x 11 in, no bleed) and a printable-patterns PDF.

Usage:
    python3 build_book.py <patterns_folder> <qr_image_or_-> <output_folder> [bonus_folder]

The patterns folder holds the Flow images; their names end in _<8-char id>.jpg,
which is looked up in patterns.py.
The optional bonus folder holds extra designs (ids in BONUS_EXTRA) that only go
into the free printable PDF.
"""
import random
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter, ImageOps
from reportlab.lib.colors import Color, black, white
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

sys.path.insert(0, str(Path(__file__).parent))
from patterns import BONUS_EXTRA, KINDS, LEVEL_INFO, LEVELS, ORIGINAL_ORDER, PATTERNS, SWAPPED_OUT  # noqa: E402

# ---------------------------------------------------------------- settings
TITLE = "Wood Burning Patterns"
SUBTITLE = "65 Shaded Pyrography Templates with a Step-by-Step Burn Guide for Every Design"
TARGET_PAGES = 150
TAGLINE = "Beginner Guide · Practice Pages · Easy to Advanced · Free Printable Bonus Designs"
AUTHOR = ""          # put your author / brand name here
YEAR = "2026"

W, H = 8.5 * inch, 11 * inch
IN_M, OUT_M, TOP_M, BOT_M = 0.85 * inch, 0.6 * inch, 0.7 * inch, 0.75 * inch
INK = Color(0.1, 0.1, 0.1)
GREY = Color(0.45, 0.45, 0.45)
LIGHT = Color(0.82, 0.82, 0.82)
PALE = Color(0.95, 0.95, 0.95)

F = "/usr/share/fonts/truetype/crosextra/"
pdfmetrics.registerFont(TTFont("Serif", F + "Caladea-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif-B", F + "Caladea-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif-I", F + "Caladea-Italic.ttf"))
pdfmetrics.registerFont(TTFont("Sans", F + "Carlito-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Sym", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("Sans-B", F + "Carlito-Bold.ttf"))
pdfmetrics.registerFontFamily("Serif", normal="Serif", bold="Serif-B", italic="Serif-I", boldItalic="Serif-B")

S = {
    "h1": ParagraphStyle("h1", fontName="Serif-B", fontSize=26, leading=30, textColor=INK),
    "h2": ParagraphStyle("h2", fontName="Serif-B", fontSize=18, leading=23, textColor=INK, spaceBefore=4),
    "body": ParagraphStyle("body", fontName="Serif", fontSize=14.5, leading=21, textColor=INK),
    "small": ParagraphStyle("small", fontName="Serif", fontSize=13.5, leading=19, textColor=INK),
    "label": ParagraphStyle("label", fontName="Sans-B", fontSize=9, leading=11, textColor=GREY),
    "cell": ParagraphStyle("cell", fontName="Serif", fontSize=12.5, leading=16, textColor=INK),
    "cellb": ParagraphStyle("cellb", fontName="Serif-B", fontSize=12.5, leading=16, textColor=INK),
    "center": ParagraphStyle("center", fontName="Serif", fontSize=12, leading=17, alignment=TA_CENTER, textColor=INK),
}


# ---------------------------------------------------------------- helpers
class Page:
    def __init__(self, c, num):
        self.c, self.num = c, num
        recto = num % 2 == 1
        self.x0 = IN_M if recto else OUT_M
        self.x1 = W - (OUT_M if recto else IN_M)
        self.w = self.x1 - self.x0
        self.y = H - TOP_M

    def para(self, text, style="body", x=None, w=None, gap=6):
        p = Paragraph(text, S[style] if isinstance(style, str) else style)
        x = self.x0 if x is None else x
        w = self.w if w is None else w
        _, h = p.wrap(w, H)
        p.drawOn(self.c, x, self.y - h)
        self.y -= h + gap
        return h

    def h1(self, text, kicker=None):
        if kicker:
            self.c.setFont("Sans-B", 9.5)
            self.c.setFillColor(GREY)
            self.c.drawString(self.x0, self.y - 9, kicker.upper())
            self.y -= 18
        self.para(text, "h1", gap=4)
        self.c.setStrokeColor(INK)
        self.c.setLineWidth(1.2)
        self.c.line(self.x0, self.y, self.x0 + 0.9 * inch, self.y)
        self.y -= 16

    def bullets(self, items, style="body", gap=4, mark="•"):
        for it in items:
            self.para(f"{mark}&nbsp;&nbsp;{it}", ParagraphStyle("b", parent=S[style], leftIndent=14,
                                                               firstLineIndent=-14), gap=gap)

    def numbered(self, items, style="body", gap=5):
        for i, it in enumerate(items, 1):
            self.para(f"<b>{i}.</b>&nbsp;&nbsp;{it}", ParagraphStyle("n", parent=S[style], leftIndent=18,
                                                                     firstLineIndent=-18), gap=gap)

    def table(self, rows, widths, header=True, gap=10):
        data = [[Paragraph(str(cell), S["cellb" if (header and r == 0) or ci == 0 else "cell"])
                 for ci, cell in enumerate(row)] for r, row in enumerate(rows)]
        t = Table(data, colWidths=[w * self.w for w in widths])
        st = [("FONT", (0, 0), (-1, -1), "Serif"), ("GRID", (0, 0), (-1, -1), 0.5, LIGHT), ("VALIGN", (0, 0), (-1, -1), "TOP"),
              ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]
        if header:
            st.append(("BACKGROUND", (0, 0), (-1, 0), PALE))
        t.setStyle(TableStyle(st))
        _, h = t.wrap(self.w, H)
        t.drawOn(self.c, self.x0, self.y - h)
        self.y -= h + gap

    def tipbox(self, title, text, gap=12):
        p = Paragraph(text, S["small"])
        _, h = p.wrap(self.w - 28, H)
        bh = h + 32
        c = self.c
        c.setFillColor(PALE)
        c.setStrokeColor(LIGHT)
        c.roundRect(self.x0, self.y - bh, self.w, bh, 6, fill=1, stroke=1)
        c.setFillColor(INK)
        c.rect(self.x0, self.y - bh, 4, bh, fill=1, stroke=0)
        c.setFont("Sans-B", 9.5)
        c.drawString(self.x0 + 16, self.y - 16, title.upper())
        p.drawOn(c, self.x0 + 16, self.y - 22 - h)
        self.y -= bh + gap

    def footer(self):
        if self.y < BOT_M - 2:
            print(f"WARNING: page {self.num} overflows by {BOT_M - self.y:.0f}pt")
        c = self.c
        c.setFont("Sans", 9)
        c.setFillColor(GREY)
        if self.num % 2:
            c.drawRightString(self.x1, 0.42 * inch, str(self.num))
            c.drawString(self.x0, 0.42 * inch, TITLE)
        else:
            c.drawString(self.x0, 0.42 * inch, str(self.num))

    def write_lines(self, n, gap=24, x=None, w=None):
        x = self.x0 if x is None else x
        w = self.w if w is None else w
        self.c.setStrokeColor(LIGHT)
        self.c.setLineWidth(0.6)
        for _ in range(n):
            self.y -= gap
            self.c.line(x, self.y, x + w, self.y)


def dots(c, x, y, n, of=3, r=3.2):
    for i in range(of):
        c.setStrokeColor(INK)
        c.setFillColor(INK if i < n else white)
        c.circle(x + i * 10, y, r, fill=1, stroke=1)


# ---------------------------------------------------------------- technique drawings
def frame(c, x, y, w, h):
    c.setStrokeColor(LIGHT)
    c.setLineWidth(0.6)
    c.rect(x, y, w, h)


def stipple(c, x, y, w, h, seed=1, dmin=0.0, dmax=1.0):
    rnd = random.Random(seed)
    c.setFillColor(INK)
    n = int(w * h / 6)
    for _ in range(n):
        px, py = rnd.random(), rnd.random()
        if rnd.random() < dmin + (dmax - dmin) * px:
            c.circle(x + px * w, y + py * h, 0.55, fill=1, stroke=0)


def hatch(c, x, y, w, h, cross=False):
    c.setStrokeColor(INK)
    c.setLineWidth(0.5)
    xx, step = 2.0, 7.0
    while xx < w:
        c.line(x + xx, y + 2, x + xx, y + h - 2)
        step = max(2.6, step * 0.9)
        xx += step
    if cross:
        yy, step = 2.0, 7.0
        while yy < h:
            x_start = w * (1 - yy / h) * 0.0
            c.line(x + w * 0.35 + x_start, y + yy, x + w - 2, y + yy)
            step = max(3.0, step * 0.88)
            yy += step


def pull_strokes(c, x, y, w, h, seed=3):
    rnd = random.Random(seed)
    c.setStrokeColor(INK)
    c.setLineWidth(0.55)
    for _ in range(int(w * h / 22)):
        px, py = rnd.random() * w, rnd.random() * (h - 14)
        ln = 8 + rnd.random() * 7
        dx = 3 + rnd.random() * 3
        p = c.beginPath()
        p.moveTo(x + px, y + py)
        p.curveTo(x + px + dx * 0.3, y + py + ln * 0.5, x + px + dx * 0.7, y + py + ln * 0.8, x + px + dx, y + py + ln)
        c.drawPath(p, stroke=1, fill=0)


def scumble(c, x, y, w, h, seed=5):
    rnd = random.Random(seed)
    c.setStrokeColor(INK)
    c.setLineWidth(0.45)
    for _ in range(int(w * h / 30)):
        px, py = rnd.random(), rnd.random()
        if rnd.random() < 0.25 + 0.75 * px:
            c.circle(x + 3 + px * (w - 6), y + 3 + py * (h - 6), 1.5 + rnd.random() * 1.5, fill=0, stroke=1)


def line_weights(c, x, y, w, h):
    c.setStrokeColor(INK)
    c.setLineCap(1)
    for i, lw in enumerate([0.5, 1.2, 2.2]):
        yy = y + h - 12 - i * (h - 20) / 2
        p = c.beginPath()
        p.moveTo(x + 6, yy)
        p.curveTo(x + w * 0.35, yy + 8, x + w * 0.65, yy - 8, x + w - 6, yy)
        c.setLineWidth(lw)
        c.drawPath(p, stroke=1, fill=0)
    c.setLineCap(0)


def value_scale(c, x, y, w, h, steps=5, labels=True):
    bw = w / steps
    for i in range(steps):
        bx = x + i * bw
        frame(c, bx, y, bw, h)
        if i:
            stipple(c, bx + 1, y + 1, bw - 2, h - 2, seed=10 + i, dmin=0.2 * i * 0.9, dmax=0.2 * i * 0.9 + 0.05)
            if i >= 3:
                hatch_light(c, bx + 1, y + 1, bw - 2, h - 2, spacing=6 - i)
        if labels:
            c.setFont("Sans", 8)
            c.setFillColor(GREY)
            c.drawCentredString(bx + bw / 2, y - 10, ["white", "light", "medium", "dark", "darkest"][i] if steps == 5 else str(i + 1))


def hatch_light(c, x, y, w, h, spacing=4):
    c.setStrokeColor(INK)
    c.setLineWidth(0.4)
    xx = 1.0
    while xx < w:
        c.line(x + xx, y + 1, x + xx, y + h - 1)
        xx += max(2.6, spacing)


def stroke_ends(c, x, y, w, h):
    """bad: blobs at start/end ; good: tapered 'landing' strokes"""
    c.setStrokeColor(INK)
    c.setFillColor(INK)
    yy = y + h * 0.7
    c.setLineWidth(1)
    c.line(x + 10, yy, x + w - 10, yy)
    c.circle(x + 10, yy, 2.6, fill=1, stroke=0)
    c.circle(x + w - 10, yy, 2.6, fill=1, stroke=0)
    c.setFont("Sans", 10)
    c.setFillColor(GREY)
    c.drawString(x + 10, yy + 8, "Wrong: tip stopped on the wood, leaving dark blobs at both ends")
    yy = y + h * 0.25
    p = c.beginPath()
    p.moveTo(x + 10, yy)
    p.curveTo(x + w * 0.3, yy + 0.9, x + w * 0.7, yy + 0.9, x + w - 10, yy)
    p.curveTo(x + w * 0.7, yy - 0.9, x + w * 0.3, yy - 0.9, x + 10, yy)
    c.setFillColor(INK)
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(GREY)
    c.drawString(x + 10, yy + 8, "Right: moving while touching down and lifting, leaving clean tapered ends")


def transfer_diagram(c, x, y, w, h):
    """layered drawing: board, graphite paper, pattern with tape hinge"""
    c.setLineWidth(0.8)
    # board
    c.setStrokeColor(INK)
    c.setFillColor(PALE)
    c.roundRect(x, y, w * 0.78, h * 0.62, 6, fill=1, stroke=1)
    for i in range(6):
        yy = y + 8 + i * h * 0.09
        c.setStrokeColor(LIGHT)
        c.bezier(x + 6, yy, x + w * 0.25, yy + 4, x + w * 0.5, yy - 4, x + w * 0.76, yy)
    # graphite sheet
    c.setStrokeColor(INK)
    c.setFillColor(Color(0.55, 0.55, 0.55))
    c.rect(x + w * 0.08, y + h * 0.12, w * 0.62, h * 0.5, fill=1, stroke=1)
    # pattern sheet, slightly lifted
    c.setFillColor(white)
    c.rect(x + w * 0.16, y + h * 0.2, w * 0.62, h * 0.58, fill=1, stroke=1)
    c.setStrokeColor(GREY)
    c.circle(x + w * 0.47, y + h * 0.49, h * 0.16)
    c.circle(x + w * 0.47, y + h * 0.49, h * 0.08)
    # tape
    c.setFillColor(Color(0.85, 0.85, 0.85))
    c.setStrokeColor(GREY)
    for tx in (0.25, 0.6):
        c.rect(x + w * tx, y + h * 0.74, w * 0.1, h * 0.08, fill=1, stroke=1)
    c.setFont("Sans", 8.5)
    c.setFillColor(INK)
    lx = x + w * 0.82
    for ty, txt in ((0.78, "tape: hinge on top"), (0.55, "pattern (face up)"), (0.3, "graphite paper"),
                    (0.08, "wood (sanded)")):
        c.drawString(lx, y + h * ty, txt)


# ---------------------------------------------------------------- image prep
def prep_image(src: Path, dst: Path, box_w_in: float, box_h_in: float):
    if dst.exists():
        return dst
    im = Image.open(src).convert("L")
    a = np.asarray(im, dtype=np.float32)
    # paper colour = bright border pixels -> push it to pure white
    border = np.concatenate([a[:20].ravel(), a[-20:].ravel(), a[:, :20].ravel(), a[:, -20:].ravel()])
    paper = np.percentile(border, 60)
    white_pt = max(150.0, min(250.0, paper - 6))
    a = np.clip(a * 255.0 / white_pt, 0, 255)
    im = Image.fromarray(a.astype(np.uint8))
    # trim white margins so the design is as big as possible
    bbox = ImageOps.invert(im).point(lambda v: 255 if v > 30 else 0).getbbox()
    if bbox:
        pad = 12
        bbox = (max(0, bbox[0] - pad), max(0, bbox[1] - pad), min(im.width, bbox[2] + pad), min(im.height, bbox[3] + pad))
        im = im.crop(bbox)
    # scale to 300 dpi at the size it will print
    scale = min(box_w_in * 300 / im.width, box_h_in * 300 / im.height)
    if abs(scale - 1) > 0.02:
        im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
        if scale > 1.4:
            im = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
    im.save(dst, quality=92)
    return dst


# ---------------------------------------------------------------- the book
class Book:
    def __init__(self, pat_dir, qr, out_dir, bonus_dir=None):
        self.out = Path(out_dir)
        self.out.mkdir(parents=True, exist_ok=True)
        self.cache = self.out / ".prepared"
        self.cache.mkdir(exist_ok=True)
        self.qr = None if qr == "-" else qr
        files = {}
        for d in [pat_dir] + ([bonus_dir] if bonus_dir else []):
            for f in Path(d).iterdir():
                m = re.search(r"_([0-9a-f]{8})\.(jpe?g|png)$", f.name)
                if m:
                    files[m.group(1)] = f
        self.items, self.bonus = [], []          # bonus: digital-only extras in the free printable
        for pid, old_page in ORIGINAL_ORDER:     # same order as the original book
            title, level, kind, tip = PATTERNS[pid]
            self.items.append(dict(id=pid, title=title, level=level, kind=kind, tip=tip, src=files[pid]))
        if bonus_dir:
            for pid, title in BONUS_EXTRA.items():
                self.bonus.append(dict(id=pid, title=title, src=files[pid]))
        for pid in SWAPPED_OUT:                  # outline designs taken out of the printed book
            if pid in files:
                self.bonus.append(dict(id=pid, title=PATTERNS[pid][0], src=files[pid]))
        for i, it in enumerate(self.items, 1):
            it["n"] = i
        for i, it in enumerate(self.bonus, 1):
            it["n"] = f"B{i}"
        for it in self.items + self.bonus:
            it["img"] = prep_image(it["src"], self.cache / f"{it['id']}.jpg", 7.05, 9.3)

    # -- page plan: list of (kind, payload); numbers known before drawing
    def plan(self):
        P = [("title", None), ("freepdf", None), ("contents", None), ("howto", None),
             ("tools", None), ("safety", None), ("wood", None), ("prep", None), ("transfer", None),
             ("heat", None), ("techniques", None), ("tone", None), ("firstburn", None), ("mistakes", None),
             ("finish", None), ("practice_lines", None), ("practice_tones", None)]
        if len(P) % 2 == 0:           # burn guide must land on an even page, pattern on the odd page after it
            P.append(("notes", None))
        for it in self.items:
            P.append(("guide", it))
            P.append(("pattern", it))
        for k in range(-(-len(self.items) // 33)):
            P.append(("index", k))
        P.append(("thanks", None))
        while len(P) < TARGET_PAGES:
            P.insert(len(P) - 1, ("notes", None))
        if len(P) > TARGET_PAGES:
            print(f"WARNING: {len(P)} pages, more than the target of {TARGET_PAGES}")
        self.pages = P
        self.where = {}
        for i, (k, v) in enumerate(P, 1):
            if k == "pattern":
                v["page"] = i
            self.where.setdefault(k if k != "divider" else f"divider-{v}", i)
        return P

    def build(self, name="Wood_Burning_Patterns_Interior.pdf"):
        self.plan()
        c = canvas.Canvas(str(self.out / name), pagesize=(W, H), initialFontName="Serif")
        c.setTitle(TITLE)
        c.setAuthor(AUTHOR or TITLE)
        for i, (k, v) in enumerate(self.pages, 1):
            pg = Page(c, i)
            getattr(self, "p_" + k)(pg, v) if v is not None else getattr(self, "p_" + k)(pg)
            c.showPage()
        c.save()
        return self.out / name, len(self.pages)

    # ------------------------------------------------ front matter
    def p_title(self, pg):
        c = pg.c
        y = H * 0.66
        c.setFillColor(INK)
        c.setFont("Serif-B", 42)
        c.drawCentredString(W / 2, y, TITLE)
        c.setStrokeColor(INK)
        c.setLineWidth(1)
        c.line(W / 2 - 60, y - 22, W / 2 + 60, y - 22)
        pg.y = y - 40
        pg.para(SUBTITLE, ParagraphStyle("st", parent=S["center"], fontSize=17, leading=23, fontName="Serif-I"),
                x=W / 2 - 2.6 * inch, w=5.2 * inch)
        pg.y -= 10
        pg.para(TAGLINE, ParagraphStyle("tg", parent=S["center"], fontName="Sans", fontSize=11, textColor=GREY),
                x=W / 2 - 2.6 * inch, w=5.2 * inch)
        if AUTHOR:
            c.setFont("Serif", 14)
            c.drawCentredString(W / 2, 1.6 * inch, AUTHOR)

    def p_copyright(self, pg, at_y=True):
        if at_y:
            pg.y = H * 0.45
        txt = [
            f"<b>{TITLE}</b>",
            f"Copyright © {YEAR}{' ' + AUTHOR if AUTHOR else ''}. All rights reserved.",
            "You may trace, transfer and burn the patterns in this book for personal projects and for gifts, "
            "and you may sell items you burned yourself by hand. You may not copy, share or sell the patterns "
            "themselves, in print or digital form.",
            "<b>Safety notice.</b> Wood burning uses tools that get extremely hot and produces smoke. Always "
            "follow the instructions that came with your tool, work in a ventilated area and keep tools away "
            "from children. The author is not responsible for any injury or damage that results from the use "
            "of the information in this book.",
        ]
        for t in txt:
            pg.para(t, "small", gap=10)

    def p_freepdf(self, pg):
        pg.h1("Don't cut up your book", "Free printable patterns")
        pg.para("Every pattern in this book is also available as a <b>printable PDF</b>. Print a pattern at any "
                "size, as many times as you like, and keep this book whole for reference.")
        pg.para(f"<b>Bonus:</b> the download also includes {len(self.bonus)} extra wildlife and practice designs that are not printed in this book." if self.bonus else "<b>Bonus:</b> the download also includes extra designs that are not printed in this book.")
        pg.para("Scan the code with your phone camera to download it:")
        if self.qr:
            pg.c.drawImage(self.qr, W / 2 - 1.1 * inch, pg.y - 2.3 * inch, 2.2 * inch, 2.2 * inch,
                           preserveAspectRatio=True)
            pg.y -= 2.6 * inch
        pg.h = pg.y
        pg.tipbox("Printing tips", "Print on plain paper at 100% (\"actual size\") for the size shown in the book. "
                  "To fit a smaller or larger board, use the scale setting of your printer or a copy shop: "
                  "80% for a smaller piece, 120 to 150% for a bigger one. Measure your board first, then choose the size.")
        pg.para("You may also photocopy a pattern for your own use. The patterns are printed on one side only, "
                "so you can carefully cut along the inner margin if you prefer.", "small")
        pg.footer()

    def p_contents(self, pg):
        pg.h1("Contents")
        w = self.where
        rows = [
            ("How to use this book", w["howto"]),
            ("Part 1: Beginner guide", None),
            ("What you need", w["tools"]), ("Safety first", w["safety"]), ("Choosing your wood", w["wood"]),
            ("Preparing the surface", w["prep"]), ("Transferring a pattern", w["transfer"]),
            ("Heat, speed and pressure", w["heat"]), ("Six techniques to master", w["techniques"]),
            ("Building tone: light to dark", w["tone"]), ("Your first burn, step by step", w["firstburn"]),
            ("Fixing mistakes", w["mistakes"]), ("Finishing and sealing", w["finish"]),
            ("Part 2: Practice pages", w["practice_lines"]),
            ("Part 3: The patterns", None),
            (f"Patterns 1 to {len(self.items)}, each with its Burn Guide", w["guide"]),
            ("Index of all patterns", w["index"]),
        ]
        c = pg.c
        for t, n in rows:
            if n is None:
                pg.y -= 8
                c.setFont("Serif-B", 13.5)
                c.setFillColor(INK)
                c.drawString(pg.x0, pg.y - 12, t)
                pg.y -= 22
                continue
            c.setFont("Serif", 12.5)
            c.setFillColor(INK)
            c.drawString(pg.x0 + 12, pg.y - 12, t)
            c.drawRightString(pg.x1, pg.y - 12, str(n))
            tw = pdfmetrics.stringWidth(t, "Serif", 12.5)
            c.setStrokeColor(LIGHT)
            c.setDash(1, 3)
            c.line(pg.x0 + 18 + tw, pg.y - 12, pg.x1 - 24, pg.y - 12)
            c.setDash()
            pg.y -= 22
        pg.footer()

    def p_howto(self, pg):
        pg.h1("How to use this book")
        pg.para("This book is made for people who have never held a wood burning pen, and for those who want "
                "to get better. It has three parts:")
        pg.bullets([
            "<b>Part 1, the beginner guide</b>, explains tools, wood, safety, transferring and the six techniques "
            "you need. Read it once before you start; come back to it any time.",
            "<b>Part 2, practice pages</b>, are drills you transfer to scrap wood to learn control and tone.",
            f"<b>Part 3, {len(self.items)} patterns</b>, each marked Easy, Medium or Advanced with dots. Every pattern has its own "
            "<b>Burn Guide</b> on the facing page: time, wood size, which tips to use, step-by-step instructions, "
            "a pro tip, and space for your own notes and heat settings.",
        ])
        pg.y -= 4
        pg.para("<b>Difficulty</b>", "h2")
        for lvl in LEVELS:
            info = LEVEL_INFO[lvl]
            dots(pg.c, pg.x0 + 4, pg.y - 7, info["dots"])
            pg.para(f"<b>{lvl}</b>: {info['intro']}", x=pg.x0 + 42, w=pg.w - 42, gap=8)
        pg.y -= 4
        pg.para("<b>About the shading in the patterns</b>", "h2")
        pg.para("The patterns are drawn the way they will be burned: dots (stippling), lines (hatching) and short "
                "strokes. You do not need to transfer every dot. Transfer the outlines and the main shadow edges, "
                "then keep the book open next to your board and copy the shading by eye.")
        pg.tipbox("Start here", "Burn two or three Easy patterns before you try a Medium one, even if you have some "
                  "experience. Every pen, tip and piece of wood behaves a little differently, and easy patterns "
                  "teach you how yours behaves.")
        pg.footer()

    def p_tools(self, pg):
        pg.h1("What you need", "Part 1 · Beginner guide")
        pg.para("<b>The burner</b>", "h2")
        pg.table([
            ["Type", "What it is", "Good for"],
            ["Solid-point pen", "Looks like a soldering iron. Screw-in brass tips. Often one fixed heat or a simple dial.",
             "Low-cost start, bold lines, lettering, gourds."],
            ["Wire-nib burner", "A control box with a heat dial and light pens with thin wire tips. Heats and cools in seconds.",
             "Fine detail, shading, everything in this book. Recommended."],
        ], [0.22, 0.48, 0.30])
        pg.para("<b>The tips you will use most</b>", "h2")
        pg.table([
            ["Tip", "Shape", "Use it for"],
            ["Writing / ball tip", "A small round ball or loop", "Outlines, lettering, stippling, smooth curves in any direction."],
            ["Shading tip", "A flat spoon or paddle", "Soft, even tone over larger areas."],
            ["Skew / knife tip", "A thin angled blade", "Crisp straight lines, fur and feather strokes, fine detail."],
            ["Universal tip", "A wedge (solid-point pens)", "Lines with the edge, shading with the flat side."],
        ], [0.25, 0.30, 0.45])
        pg.para("<b>Other supplies</b>", "h2")
        pg.bullets([
            "Wood: basswood rounds or boards (see page %d)." % self.where["wood"],
            "Sandpaper in 220 and 320 or 400 grit, and a soft brush or cloth for dust.",
            "Graphite transfer paper (not carbon paper), a pencil, painter's tape and a ballpoint pen.",
            "A kneaded or white eraser to remove pencil lines after burning.",
            "Needle-nose pliers to change hot tips, and a small fan or open window for ventilation.",
            "Fine sandpaper (600 grit or finer) or a leather strop to keep tips clean.",
        ], "small", gap=3)
        pg.footer()

    def p_safety(self, pg):
        pg.h1("Safety first")
        pg.para("A wood burning tip reaches several hundred degrees. A few simple habits keep you safe:")
        pg.bullets([
            "<b>Always use the stand.</b> Put the pen in its stand every time you stop, even for a second.",
            "<b>Ventilate.</b> Work near an open window or let a small fan blow the smoke away from your face, "
            "not toward it. Take breaks.",
            "<b>Burn only natural wood.</b> Never burn painted, varnished, pressure-treated wood, MDF, "
            "particleboard or plastic. They give off harmful fumes.",
            "<b>Change tips safely.</b> Turn the unit off and use pliers. Tips stay hot for a while.",
            "<b>Protect your table.</b> Work on a heat-resistant surface and keep paper and cloth away from the stand.",
            "<b>Unplug when done</b> and store the burner out of reach of children and pets.",
            "<b>Watch your hand.</b> Hold the pen by the grip, not near the tip. Some pens get warm with long use: "
            "rest and let it cool.",
        ], gap=6)
        pg.tipbox("Comfort tip", "Rest your hand on a folded paper towel while you work. It keeps sweat and skin oils "
                  "off the wood, which can cause blotchy burning, and it protects your finished areas.")
        pg.para("<b>Before every session</b>", "h2")
        pg.bullets(["Window open or fan on", "Stand in place, cord out of the way", "Pliers and a cleaned tip ready",
                    "Scrap wood ready for a test burn", "Tea or water out of elbow reach"], mark='<font name="Sym">☐</font>', gap=3)
        pg.footer()

    def p_wood(self, pg):
        pg.h1("Choosing your wood")
        pg.para("The right wood makes burning easy. Look for wood that is light in color, smooth, with fine and even grain.")
        pg.table([
            ["Wood", "How it burns", "Rating for beginners"],
            ["Basswood (linden)", "Soft, pale, very even grain. Burns smooth and predictable. Rounds with bark are easy to find.", "5 of 5: best choice"],
            ["Birch plywood", "Pale and smooth, cheap, good for practice. The thin top layer can burn through if you press hard.", "4 of 5: great for practice"],
            ["Poplar", "Light and fairly even, but may have green or grey streaks.", "3 of 5: good"],
            ["Maple", "Hard and very pale. Needs more heat and patience, gives crisp detail.", "3 of 5: for later"],
            ["Pine", "Soft and hard rings side by side and sticky resin. Lines wander and smoke.", "1 of 5: avoid at first"],
            ["Oak, ash", "Open grain with deep pores. Fine lines skip.", "1 of 5: avoid at first"],
        ], [0.22, 0.53, 0.25])
        pg.para("<b>Other surfaces you can burn</b>", "h2")
        pg.para("Cork coasters, natural leather (vegetable-tanned only), dried gourds, unfinished wooden spoons and "
                "cutting boards (burn on the back, not the cutting side), and thick watercolor paper.")
        pg.tipbox("Choosing a board", "Hold the board flat to a window and look across it. Pick one without dark "
                  "streaks, cracks or knots in the area where your design will go. Check the size you need on each "
                  "pattern's Burn Guide.")
        pg.para("<b>Where to find wood</b>", "h2")
        pg.para("Craft stores and online shops sell basswood rounds (\"live edge\" slices with bark) and smooth "
                "basswood boards in many sizes. Hardware stores sell birch plywood: ask for a cabinet grade with a "
                "smooth face. Buy a few extra small pieces for testing.", "small")
        pg.footer()

    def p_prep(self, pg):
        pg.h1("Preparing the surface")
        pg.para("Smooth wood is the secret to clean lines. On rough wood the tip catches and skips.")
        pg.numbered([
            "<b>Sand with the grain</b> using 220 grit on a sanding block. Use light, even strokes.",
            "<b>Finish with 320 or 400 grit</b> until the surface feels silky.",
            "<b>Optional, for the smoothest surface:</b> wipe the board with a damp cloth, let it dry, and sand "
            "lightly again. This removes fibers that would stand up later.",
            "<b>Remove all dust</b> with a soft brush or a dry cloth.",
            "<b>Check under side light.</b> Hold a lamp low to the side. Scratches and bumps cast shadows: sand them out now.",
            "<b>Test on the back.</b> Burn a few lines on the back or the edge to feel how this piece of wood reacts.",
        ], gap=8)
        pg.tipbox("Plan the placement", "Lay a paper copy of the pattern on the board before transferring. Move it "
                  "around until it sits well, away from knots and cracks, and with room for a hanging hole or a "
                  "name if you want one.")
        pg.para("<b>Keep it clean</b>", "h2")
        pg.para("Wash your hands before you start, and avoid hand cream. Graphite smudges can be lifted with a "
                "kneaded eraser before burning; once burned over, they stay. Store prepared boards flat in a dry place.", "small")
        pg.footer()

    def p_transfer(self, pg):
        pg.h1("Transferring a pattern")
        pg.para("You only need to transfer <b>outlines and the main shadow edges</b>. Shading is added by eye.")
        transfer_diagram(pg.c, pg.x0 + 10, pg.y - 1.35 * inch, pg.w * 0.6, 1.3 * inch)
        pg.y -= 1.5 * inch
        pg.para("<b>Method 1: graphite transfer paper</b> (easiest)", "h2")
        pg.numbered([
            "Tape the pattern to the board along the top edge only, so it works like a hinge.",
            "Slide graphite paper, dark side down, under the pattern.",
            "Trace the lines with a ballpoint pen and light pressure. Lift a corner now and then to check.",
        ], "small", gap=3)
        pg.para("<b>Method 2: pencil rub-on</b> (no special paper)", "h2")
        pg.numbered([
            "Turn the printed pattern over and cover the back of the lines with a soft pencil (2B to 6B).",
            "Tape it face up on the board and trace the lines. The graphite on the back transfers to the wood.",
        ], "small", gap=3)
        pg.para("<b>Method 3: heat transfer</b> (for solid-point pens)", "h2")
        pg.para("Print a <b>mirrored</b> copy on a laser printer (inkjet does not work). Tape it face down and rub "
                "it with a transfer tip at low heat; the toner melts onto the wood. Practice on scrap first.", "small")
        pg.tipbox("Avoid carbon paper", "Office carbon paper leaves waxy ink that does not erase and can bleed into "
                  "the wood when heated. Use graphite paper and erase leftover lines after burning.")
        pg.table([["Which method?", "Best when"],
                  ["Graphite paper", "You are starting out, or the wood is light in color. Fast and clean."],
                  ["Pencil rub-on", "You have no transfer paper, or the pattern is small."],
                  ["Heat transfer", "You use a solid-point pen and want very precise lines."]], [0.3, 0.7])
        pg.footer()

    def p_heat(self, pg):
        pg.h1("Heat, speed and pressure")
        pg.para("How dark a mark gets depends on three things. Learn to control them and you can burn anything:")
        pg.bullets([
            "<b>Heat:</b> higher heat burns darker, but too much heat makes halos and rough lines.",
            "<b>Speed:</b> moving slowly burns darker, moving quickly burns lighter. Speed is your main control.",
            "<b>Pressure:</b> press lightly, like writing with a soft pencil. Let the heat do the work. Pressing "
            "hard digs grooves and bends wire tips.",
        ], gap=6)
        pg.para("<b>Starting settings</b> (wire-nib burner with a 1 to 10 dial)", "h2")
        pg.table([
            ["Goal", "Heat", "Speed", "Tip"],
            ["Very light tone", "2 to 3", "Fast", "Shading tip"],
            ["Light to medium shading", "3 to 5", "Medium", "Shading tip"],
            ["Outlines", "4 to 6", "Steady", "Writing tip"],
            ["Dark accents", "6 to 7", "Slow", "Writing or shading tip"],
            ["Fine fur and feather strokes", "4 to 6", "Quick flicks", "Skew tip"],
        ], [0.36, 0.17, 0.2, 0.27])
        pg.para("Every burner, tip and board is different, so these are only starting points. Test on scrap from "
                "the same board and write your best settings in the <b>Burn notes</b> on each pattern's guide page.", "small")
        pg.tipbox("Layers beat heat", "For a dark area, make several light passes instead of one hot, slow pass. "
                  "Layers give a smooth, rich tone. One hot pass gives a scorched, uneven patch that is hard to fix.")
        pg.footer()

    def p_techniques(self, pg):
        pg.h1("Six techniques to master")
        pg.para("Every pattern in this book is made from these six marks. The light-to-dark swatches show how each one builds tone.")
        c = pg.c
        items = [
            ("Line work", "Thin, medium and bold lines. Vary the weight: bold for outer edges, thin for details.", line_weights),
            ("Stippling", "Dots made by touching and lifting the writing tip. More dots, closer together, make darker tones. Great for skies and soft shadows.", lambda c, x, y, w, h: stipple(c, x, y, w, h, 2, 0.05, 0.95)),
            ("Hatching", "Parallel lines. Closer lines give darker tones. Follow the shape of the object.", lambda c, x, y, w, h: hatch(c, x, y, w, h)),
            ("Crosshatching", "A second layer of lines crossing the first. Used for the deepest shadows.", lambda c, x, y, w, h: hatch(c, x, y, w, h, cross=True)),
            ("Pull strokes", "Short strokes that start dark and flick out light. Lift the pen while still moving. For fur, feathers, grass and hair.", pull_strokes),
            ("Scumbling", "Tiny overlapping circles. Gives a soft, rough texture for stone, bark, seeds and backgrounds.", scumble),
        ]
        sw, sh = 2.3 * inch, 1.2 * inch
        for title, text, fn in items:
            y0 = pg.y - sh
            frame(c, pg.x0, y0, sw, sh)
            fn(c, pg.x0 + 2, y0 + 2, sw - 4, sh - 4)
            save = pg.y
            pg.para(f"<b>{title}</b>", "h2", x=pg.x0 + sw + 16, w=pg.w - sw - 16, gap=1)
            pg.para(text, "small", x=pg.x0 + sw + 16, w=pg.w - sw - 16)
            pg.y = min(pg.y, save - sh) - 12
        pg.footer()

    def p_tone(self, pg):
        pg.h1("Building tone: light to dark")
        pg.para("A burn looks three-dimensional when it has a full range of tones: bare-wood highlights, soft "
                "middle tones and a few deep darks. A <b>value scale</b> is your map:")
        value_scale(pg.c, pg.x0 + 10, pg.y - 0.9 * inch, pg.w - 20, 0.85 * inch)
        pg.y -= 1.25 * inch
        pg.numbered([
            "<b>Decide where the light comes from</b> before you start (usually the top left). Shadows fall on the opposite side.",
            "<b>Save the highlights.</b> Bare wood is your brightest white. Once it is burned, it cannot be made lighter, so leave highlights untouched from the start.",
            "<b>Build up slowly.</b> Shade the whole shadow area with one light layer, then add a second layer to the darker part, and a third only to the darkest part.",
            "<b>Blend the edges.</b> Finish each shaded area with a lighter, faster pass where it meets a lighter area, so there are no hard steps.",
            "<b>Step back.</b> Look at your piece from two meters away every 20 minutes. Tone is easier to judge from a distance.",
        ], gap=7)
        pg.tipbox("Squint test", "Half-close your eyes and compare your board to the pattern. Squinting hides the "
                  "detail and shows only light and dark, so you will quickly see which areas need another layer.")
        pg.footer()

    def p_firstburn(self, pg):
        pg.h1("Your first burn, step by step")
        pg.para("We suggest the <b>Luna Moth</b> or the <b>Simple Butterfly</b> as a first project. Plan about an hour.")
        pg.numbered([
            "<b>Prepare.</b> Sand a small basswood round and remove the dust. Open a window.",
            "<b>Transfer</b> the outline with graphite paper. Erase any smudges with a kneaded eraser.",
            "<b>Warm up.</b> Fit the writing tip, set the heat to about 4 and burn a few lines and dots on scrap or on the back.",
            "<b>Hold the pen like a pencil</b>, a little further back than usual. Rest your hand on a paper towel.",
            "<b>Burn the outlines.</b> Start moving before the tip touches the wood and keep moving as you lift it, "
            "like a plane landing and taking off. This avoids dark dots at the start and end of each line.",
            "<b>Turn the board, not your hand.</b> Always pull the pen toward you in a comfortable direction.",
            "<b>Burn with the grain when you can.</b> Going across the grain the tip bumps over hard rings; slow down a little there.",
            "<b>Add shading</b> with the shading tip at low heat, close to the body, fading out toward the wing edges.",
            "<b>Clean the tip</b> every few minutes: let it cool a moment and wipe it on fine sandpaper or a leather strop. A dirty tip burns unevenly.",
            "<b>Let it cool, erase</b> the leftover pencil lines and admire your first burn!",
        ], "small", gap=5)
        pg.y -= 6
        stroke_ends(pg.c, pg.x0, pg.y - 1.2 * inch, pg.w, 1.2 * inch)
        pg.y -= 1.35 * inch
        pg.footer()

    def p_mistakes(self, pg):
        pg.h1("Fixing mistakes")
        pg.para("Everyone makes mistakes. Most of them can be fixed or hidden:")
        pg.table([
            ["Problem", "Why it happens", "How to fix it"],
            ["Dark dots at the start or end of lines", "The tip rested on the wood before moving or after stopping.", "Touch down and lift off while moving. Practice on scrap."],
            ["Line is too dark or wide", "Heat too high or moving too slowly.", "Scrape lightly with a craft knife blade held flat, then sand with fine paper."],
            ["Line is uneven or shaky", "Wrist too stiff, or going against a hard grain ring.", "Move from the elbow, turn the board, slow down across the grain."],
            ["Shading is blotchy", "Too much heat, dirty tip, or hand oils on the wood.", "Lower the heat, clean the tip and add more light layers."],
            ["Halo of brown around a line", "Heat too high for this wood.", "Turn the heat down. Light halos sand away."],
            ["Pencil lines will not erase", "Graphite was pressed in or burned over.", "Use a kneaded eraser, then sand very lightly with 400 grit."],
            ["Wire tip bends or stops heating", "Pressing too hard, or the tip is loose.", "Press lightly. Check the screw contacts and replace worn tips."],
        ], [0.27, 0.34, 0.39])
        pg.tipbox("When it can't be fixed", "Change the design instead. A dark spot can become a shadow, a leaf, a "
                  "knot in the wood or a few extra stars. Nobody but you knows what the pattern looked like.")
        pg.footer()

    def p_finish(self, pg):
        pg.h1("Finishing and sealing")
        pg.para("A finish protects your work and makes the burned tones look richer.")
        pg.numbered([
            "<b>Erase</b> any transfer lines and sand the unburned areas very lightly with 400 grit. Brush off the dust.",
            "<b>Optional color:</b> add watercolor, watercolor pencils or thinned acrylics now, before sealing.",
            "<b>Seal</b> with one of the finishes below. Test on scrap first: some finishes darken the wood.",
            "<b>Add a hanger</b> on the back (a sawtooth hanger or a drilled hole with a ribbon) once it is dry.",
        ], gap=6)
        pg.table([
            ["Finish", "Look", "Best for"],
            ["Clear matte or satin spray", "Natural, does not yellow much", "Wall art, plaques, ornaments. Use thin coats."],
            ["Danish oil or tung oil", "Warm, deepens the wood color", "Boards, boxes, rustic pieces."],
            ["Beeswax or furniture wax", "Soft, natural sheen", "Spoons and items that are handled often."],
            ["Spar urethane", "Glossy, very tough", "Outdoor signs."],
        ], [0.3, 0.32, 0.38])
        pg.para("<b>Gift ideas</b>", "h2")
        pg.para("House signs with a family name (see the frame patterns), coasters, recipe boards, keepsake boxes, "
                "Christmas ornaments on small rounds, pet memorial plaques, bookmarks on thin veneer, and "
                "personalized wedding or birth signs.", "small")
        pg.para("<b>Caring for burned pieces</b>", "h2")
        pg.para("Keep finished pieces out of strong direct sunlight: over the years, sun fades burned tones and "
                "yellows the wood. Dust with a soft dry cloth. Burned kitchen items should be hand-washed and "
                "oiled now and then, never put in the dishwasher.", "small")
        pg.footer()

    # ------------------------------------------------ practice
    def p_practice_lines(self, pg):
        pg.h1("Practice: line control", "Part 2 · Practice pages")
        pg.para("Transfer this page to a scrap board and burn over the grey lines. Try each row at three heat "
                "settings. Aim for even lines with clean ends.", "small")
        c = pg.c
        c.setStrokeColor(Color(0.6, 0.6, 0.6))
        c.setLineWidth(0.8)
        x0, x1 = pg.x0 + 10, pg.x1 - 10
        rows_y = [pg.y - 34 - i * 66 for i in range(9)]
        labels = ["Straight lines", "Long curves", "Waves", "Zigzag", "Loops", "Circles",
                  "Dots in a row", "Short flicks", "Spirals"]
        for i, (yy, lab) in enumerate(zip(rows_y, labels)):
            c.setFont("Sans-B", 8.5)
            c.setFillColor(GREY)
            c.drawString(x0, yy + 22, lab.upper())
            if i == 0:
                for k in range(3):
                    c.line(x0, yy - k * 9, x1, yy - k * 9)
            elif i in (1, 2):
                p = c.beginPath()
                p.moveTo(x0, yy)
                n = 3 if i == 1 else 7
                seg = (x1 - x0) / n
                for k in range(n):
                    amp = 14 if k % 2 == 0 else -14
                    p.curveTo(x0 + seg * (k + 0.33), yy + amp, x0 + seg * (k + 0.66), yy + amp, x0 + seg * (k + 1), yy)
                c.drawPath(p, stroke=1, fill=0)
            elif i == 3:
                p = c.beginPath()
                p.moveTo(x0, yy - 10)
                k, xx = 0, x0
                while xx < x1:
                    xx += 14
                    p.lineTo(min(xx, x1), yy + (10 if k % 2 == 0 else -10))
                    k += 1
                c.drawPath(p, stroke=1, fill=0)
            elif i == 4:
                xx = x0 + 12
                while xx < x1 - 12:
                    c.circle(xx, yy, 9)
                    xx += 14
            elif i == 5:
                xx = x0 + 18
                r = 4
                while xx < x1 - 22:
                    c.circle(xx, yy, r)
                    xx += 2 * r + 14
                    r = min(18, r + 2)
            elif i == 6:
                xx = x0
                c.setFillColor(Color(0.6, 0.6, 0.6))
                while xx < x1:
                    c.circle(xx, yy, 0.9, fill=1, stroke=0)
                    xx += 6
            elif i == 7:
                xx = x0
                while xx < x1:
                    c.bezier(xx, yy - 12, xx + 2, yy - 2, xx + 4, yy + 4, xx + 7, yy + 12)
                    xx += 9
            elif i == 8:
                for cx in (x0 + 50, x0 + 50 + (x1 - x0 - 100) / 2, x1 - 50):
                    p = c.beginPath()
                    import math
                    for t in range(0, 360 * 3, 10):
                        r = 1 + t / 1080 * 22
                        px, py = cx + r * math.cos(math.radians(t)), yy + r * math.sin(math.radians(t))
                        (p.moveTo if t == 0 else p.lineTo)(px, py)
                    c.drawPath(p, stroke=1, fill=0)
        pg.footer()

    def p_practice_tones(self, pg):
        pg.h1("Practice: tones and textures")
        pg.para("Transfer the boxes to scrap wood. Fill each value scale from white to darkest using only the "
                "technique named. Compare them: which one gives you the smoothest steps?", "small")
        c = pg.c
        for name in ["Shading tip (smooth)", "Stippling", "Hatching", "Crosshatching"]:
            c.setFont("Sans-B", 8.5)
            c.setFillColor(GREY)
            c.drawString(pg.x0, pg.y - 10, name.upper())
            pg.y -= 16
            bw = pg.w / 5
            for i in range(5):
                frame(c, pg.x0 + i * bw, pg.y - 0.75 * inch, bw, 0.75 * inch)
            pg.y -= 0.75 * inch + 18
        c.setFont("Sans-B", 8.5)
        c.setFillColor(GREY)
        c.drawString(pg.x0, pg.y - 10, "TEXTURE SAMPLER")
        pg.y -= 16
        bw = (pg.w - 20) / 3
        for row in (["Fur (pull strokes)", "Feathers", "Tree bark"], ["Stone (scumbling)", "Water", "Grass"]):
            for i, lab in enumerate(row):
                x = pg.x0 + i * (bw + 10)
                frame(c, x, pg.y - 1.15 * inch, bw, 1.15 * inch)
                c.setFont("Sans", 8)
                c.drawString(x + 4, pg.y - 1.15 * inch + 4, lab)
            pg.y -= 1.15 * inch + 10
        pg.footer()

    def p_heatlog(self, pg):
        pg.h1("My heat test chart")
        pg.para("Burn a short line at each heat setting and speed on scrap from your board. Note what you see "
                "(light, medium, dark, too hot). Do this once for each new type of wood or tip.", "small")
        rows = [["Wood / tip:", "Fast", "Medium", "Slow"]] + [[f"Heat {h}", "", "", ""] for h in range(2, 9)]
        for k in range(2):
            pg.table(rows, [0.31, 0.23, 0.23, 0.23], gap=6)
            pg.y -= 10
        pg.para("<b>My favourite settings</b>", "h2")
        pg.write_lines(5, gap=26)
        pg.footer()

    # ------------------------------------------------ patterns
    def p_divider(self, pg, lvl):
        c = pg.c
        info = LEVEL_INFO[lvl]
        items = [i for i in self.items if i["level"] == lvl]
        c.setFont("Sans-B", 11)
        c.setFillColor(GREY)
        c.drawCentredString(W / 2, H * 0.62, "PART 3 · THE PATTERNS")
        c.setFont("Serif-B", 44)
        c.setFillColor(INK)
        c.drawCentredString(W / 2, H * 0.62 - 56, f"{lvl} Patterns")
        dots(c, W / 2 - 10, H * 0.62 - 82, info["dots"], r=5)
        pg.y = H * 0.62 - 104
        pg.para(f"Patterns {items[0]['n']} to {items[-1]['n']}", ParagraphStyle("pn", parent=S["center"], fontName="Sans", textColor=GREY),
                x=W / 2 - 2.5 * inch, w=5 * inch, gap=12)
        pg.para(info["intro"], "center", x=W / 2 - 2.5 * inch, w=5 * inch, gap=14)
        pg.para(f"Time per pattern: about {info['time']} &nbsp;·&nbsp; Board size: {info['size']}",
                ParagraphStyle("ti", parent=S["center"], fontName="Sans", fontSize=10.5, textColor=GREY),
                x=W / 2 - 2.8 * inch, w=5.6 * inch)
        pg.footer()

    def thumb_grid(self, pg, items, cols, rows, top_pad=0):
        c = pg.c
        gw = pg.w / cols
        gh = (pg.y - BOT_M - 10 - top_pad) / rows
        for k, it in enumerate(items):
            r, q = divmod(k, cols)
            x = pg.x0 + q * gw
            y = pg.y - (r + 1) * gh
            th = gh - 26
            im = Image.open(it["img"])
            s = min((gw - 12) / im.width, th / im.height)
            iw, ih = im.width * s, im.height * s
            c.drawImage(str(it["img"]), x + (gw - iw) / 2, y + 24 + (th - ih) / 2, iw, ih)
            label = f"{it['n']}. {it['title']}"
            fs = 7.5
            while fs > 5.5 and pdfmetrics.stringWidth(label, "Sans-B", fs) > gw - 6:
                fs -= 0.25
            while pdfmetrics.stringWidth(label, "Sans-B", fs) > gw - 6:
                label = label[:-2] + "…"
            c.setFont("Sans-B", fs)
            c.setFillColor(INK)
            c.drawCentredString(x + gw / 2, y + 13, label)
            c.setFont("Sans", 7.5)
            c.setFillColor(GREY)
            c.drawCentredString(x + gw / 2, y + 4, f"page {it['page']}")

    def p_levelindex(self, pg, lvl):
        items = [i for i in self.items if i["level"] == lvl]
        pg.h1(f"{lvl} patterns at a glance")
        cols = 5 if len(items) <= 20 else 6
        rows = -(-len(items) // cols)
        self.thumb_grid(pg, items, cols, max(rows, 4))
        pg.footer()

    def p_guide(self, pg, it):
        c = pg.c
        info = LEVEL_INFO[it["level"]]
        kind = KINDS[it["kind"]]
        c.setFont("Sans-B", 9.5)
        c.setFillColor(GREY)
        c.drawString(pg.x0, pg.y - 9, f"PATTERN {it['n']} OF {len(self.items)}  ·  BURN GUIDE")
        dots(c, pg.x1 - 26, pg.y - 6, info["dots"])
        c.setFont("Sans-B", 9.5)
        c.drawRightString(pg.x1 - 34, pg.y - 9, it["level"].upper())
        pg.y -= 18
        pg.para(it["title"], "h1", gap=4)
        c.setStrokeColor(INK)
        c.setLineWidth(1.2)
        c.line(pg.x0, pg.y, pg.x0 + 0.9 * inch, pg.y)
        pg.y -= 14
        # at a glance
        cells = [("TIME", info["time"]), ("BOARD SIZE", info["size"]), ("TIPS", kind["nibs"]), ("TECHNIQUES", kind["tech"])]
        cw = pg.w / 2
        ch = 0.62 * inch
        for k, (lab, val) in enumerate(cells):
            r, q = divmod(k, 2)
            x, y = pg.x0 + q * cw, pg.y - (r + 1) * ch
            c.setFillColor(PALE)
            c.setStrokeColor(white)
            c.setLineWidth(3)
            c.rect(x, y, cw, ch, fill=1, stroke=1)
            c.setFont("Sans-B", 8)
            c.setFillColor(GREY)
            c.drawString(x + 10, y + ch - 14, lab)
            p = Paragraph(val, S["cell"])
            _, h = p.wrap(cw - 20, ch)
            p.drawOn(c, x + 10, y + ch - 18 - h)
        pg.y -= 2 * ch + 18
        pg.para("Step by step", "h2", gap=4)
        pg.numbered(kind["steps"], "small", gap=4)
        pg.y -= 2
        pg.tipbox("Pro tip for this pattern", it["tip"], gap=12)
        # notes
        c.setFont("Sans-B", 9.5)
        c.setFillColor(INK)
        c.drawString(pg.x0, pg.y - 10, "MY BURN NOTES")
        pg.y -= 16
        c.setFont("Sans", 9)
        c.setFillColor(GREY)
        c.setStrokeColor(LIGHT)
        c.setLineWidth(0.6)
        fields = [("Date", "Wood"), ("Board size", "Tips used"), ("Heat: light", "medium / dark"), ("Time spent", "Gift for")]
        for a, b in fields:
            pg.y -= 22
            c.drawString(pg.x0, pg.y + 3, a)
            c.line(pg.x0 + 62, pg.y, pg.x0 + pg.w / 2 - 12, pg.y)
            c.drawString(pg.x0 + pg.w / 2, pg.y + 3, b)
            c.line(pg.x0 + pg.w / 2 + 70, pg.y, pg.x1, pg.y)
        n = int((pg.y - BOT_M - 12) // 22)
        pg.write_lines(max(0, n), gap=22)
        pg.footer()

    def p_pattern(self, pg, it):
        c = pg.c
        im = Image.open(it["img"])
        bw, bh = pg.w, H - TOP_M - BOT_M - 16
        s = min(bw / im.width, bh / im.height)
        iw, ih = im.width * s, im.height * s
        c.drawImage(str(it["img"]), pg.x0 + (bw - iw) / 2, BOT_M + 16 + (bh - ih) / 2, iw, ih)
        c.setFont("Sans", 8.5)
        c.setFillColor(GREY)
        c.drawCentredString(W / 2, 0.42 * inch, f"{it['n']}  ·  {it['title']}  ·  {it['level']}")

    # ------------------------------------------------ back matter
    def p_index(self, pg, part):
        per = 33
        items = self.items[part * per:(part + 1) * per]
        if part == 0:
            pg.h1("Index of all patterns")
        else:
            pg.y -= 6
        if items:
            self.thumb_grid(pg, items, 6, 6)
        pg.footer()

    def p_thanks(self, pg):
        pg.y = H * 0.84
        pg.para("Thank you", ParagraphStyle("ty", parent=S["h1"], alignment=TA_CENTER), x=W / 2 - 2.5 * inch, w=5 * inch, gap=16)
        pg.para("We hope this book helps you create pieces you are proud of, and gifts people will keep for years.",
                "center", x=W / 2 - 2.5 * inch, w=5 * inch, gap=12)
        pg.para("If it helped you, please consider leaving an honest review. Reviews help other beginners find "
                "the right book, and your feedback shapes the next edition.",
                "center", x=W / 2 - 2.5 * inch, w=5 * inch, gap=12)
        pg.para("Happy burning!", ParagraphStyle("hb", parent=S["center"], fontName="Serif-I", fontSize=15),
                x=W / 2 - 2.5 * inch, w=5 * inch)
        pg.y = 4.1 * inch
        self.p_copyright(pg, at_y=False)
        pg.footer()

    def p_notes(self, pg):
        pg.h1("Notes")
        n = int((pg.y - BOT_M - 10) // 24)
        pg.write_lines(n)
        pg.footer()

    # ------------------------------------------------ printable patterns pdf
    def build_printable(self, name="Printable_Patterns_Free_Download.pdf"):
        c = canvas.Canvas(str(self.out / name), pagesize=(W, H), initialFontName="Serif")
        c.setTitle(f"{TITLE}: printable patterns")
        small = self.out / ".printable"
        small.mkdir(exist_ok=True)
        for it in self.items + self.bonus:
            dst = small / f"{it['id']}.jpg"
            if not dst.exists():
                im = Image.open(it["img"])
                im.thumbnail((1500, 1950), Image.LANCZOS)   # ~190 dpi: plenty for home printing
                im.save(dst, quality=75, optimize=True)
            it_img = str(dst)
            im = Image.open(dst)
            m = 0.5 * inch
            bw, bh = W - 2 * m, H - 2 * m - 14
            s = min(bw / im.width, bh / im.height)
            iw, ih = im.width * s, im.height * s
            c.drawImage(it_img, (W - iw) / 2, m + 14 + (bh - ih) / 2, iw, ih)
            c.setFont("Sans", 8.5)
            c.setFillColor(GREY)
            c.drawCentredString(W / 2, 0.35 * inch, f"{'Bonus ' if str(it['n']).startswith('B') else ''}{it['n']}. {it['title']}  ·  {TITLE}  ·  personal use only")
            c.showPage()
        c.save()
        return self.out / name


if __name__ == "__main__":
    pat_dir, qr, out = sys.argv[1:4]
    bonus_dir = sys.argv[4] if len(sys.argv) > 4 else None
    b = Book(pat_dir, qr, out, bonus_dir)
    path, n = b.build()
    print(f"interior: {path} ({n} pages)")
    print(f"printable: {b.build_printable()}")
