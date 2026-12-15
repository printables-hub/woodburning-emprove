#!/usr/bin/env python3
"""Build the full KDP interior (8.5 x 11 in, no bleed) and a printable-patterns PDF.

Usage:
    python3 build_book.py <patterns_folder> <main_url> <backup_url> <output_folder> [bonus_folder] [--lang de|fr|it|es]

The patterns folder holds the Flow images; their names end in _<8-char id>.jpg,
which is looked up in patterns.py.
The optional bonus folder holds extra designs (ids in BONUS_EXTRA) that only go
into the free printable PDF.
"""
import argparse
import io
import importlib
import json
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

# ---------------------------------------------------------------- languages
# English is written in the code. Other editions come from i18n/<code>.py, which maps
# every English string to its translation (see set_language).
LANG = "en"
TR = {}
LEVEL_NAMES = {}
SEEN, MISSING = {}, set()


def T(s):
    """Translate a piece of book text (English text is the key)."""
    if LANG == "en":
        SEEN.setdefault(s, None)
        return s
    r = TR.get(s)
    if r is None:
        MISSING.add(s)
        return s
    return r


def LV(level):
    """Display name of a difficulty level."""
    return LEVEL_NAMES.get(level, level)


def set_language(code):
    global LANG, TR, TITLE, SUBTITLE, TAGLINE, KINDS, LEVEL_INFO, PATTERNS, BONUS_EXTRA, LEVEL_NAMES
    if code == "en":
        return
    mod = importlib.import_module(f"i18n.{code}")
    LANG, TR, LEVEL_NAMES = code, mod.STRINGS, mod.LEVELS
    TITLE, SUBTITLE, TAGLINE = mod.TITLE, mod.SUBTITLE, mod.TAGLINE
    LEVEL_INFO = {k: {**v, **mod.LEVEL_INFO[k]} for k, v in LEVEL_INFO.items()}
    assert set(mod.KINDS) == set(KINDS), "i18n KINDS must cover every kind"
    KINDS = mod.KINDS
    for pid in list(PATTERNS):
        t, lvl, kind, tip = PATTERNS[pid]
        PATTERNS[pid] = (mod.TITLES.get(pid, t), lvl, kind, mod.TIPS.get(pid, tip))
    for pid in list(BONUS_EXTRA):
        BONUS_EXTRA[pid] = mod.TITLES.get(pid, BONUS_EXTRA[pid])
    needed = [pid for pid, _ in ORIGINAL_ORDER] + list(SWAPPED_OUT) + list(BONUS_EXTRA)
    MISSING.update(f"title:{pid}" for pid in needed if pid not in mod.TITLES)
    MISSING.update(f"tip:{pid}" for pid, _ in ORIGINAL_ORDER if pid not in mod.TIPS)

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
    "fine": ParagraphStyle("fine", fontName="Serif", fontSize=11, leading=14.5, textColor=INK),
    "center": ParagraphStyle("center", fontName="Serif", fontSize=12, leading=17, alignment=TA_CENTER, textColor=INK),
}


BASE_SIZES = {k: (st.fontSize, st.leading) for k, st in S.items()}
TEXT_SCALES = (1.0, 0.96, 0.92, 0.88, 0.85, 0.82)


def set_text_scale(f):
    for k, (fs, ld) in BASE_SIZES.items():
        S[k].fontSize, S[k].leading = fs * f, ld * f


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
        self.overflow = max(0.0, BOT_M - 2 - self.y)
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
            c.drawCentredString(bx + bw / 2, y - 10, T(["white", "light", "medium", "dark", "darkest"][i]) if steps == 5 else str(i + 1))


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
    c.drawString(x + 10, yy + 8, T("Wrong: tip stopped on the wood, leaving dark blobs at both ends"))
    yy = y + h * 0.25
    p = c.beginPath()
    p.moveTo(x + 10, yy)
    p.curveTo(x + w * 0.3, yy + 0.9, x + w * 0.7, yy + 0.9, x + w - 10, yy)
    p.curveTo(x + w * 0.7, yy - 0.9, x + w * 0.3, yy - 0.9, x + 10, yy)
    c.setFillColor(INK)
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(GREY)
    c.drawString(x + 10, yy + 8, T("Right: moving while touching down and lifting, leaving clean tapered ends"))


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
    for ty, txt in ((0.78, T("tape: hinge on top")), (0.55, T("pattern (face up)")), (0.3, T("graphite paper")),
                    (0.08, T("wood (sanded)"))):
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


def draw_qr(c, url, x, y, size):
    """A static, vector QR code (no redirect service), drawn as plain squares so no font is referenced."""
    from reportlab.graphics.barcode import qrencoder
    q = qrencoder.QRCode(None, qrencoder.QRErrorCorrectLevel.M)
    q.addData(url)
    q.make()
    n = q.getModuleCount()
    quiet = 4
    m = size / (n + 2 * quiet)
    c.saveState()
    c.setFillColor(white)
    c.rect(x, y, size, size, stroke=0, fill=1)
    c.setFillColor(black)
    for r in range(n):
        for col in range(n):
            if q.isDark(r, col):
                c.rect(x + (col + quiet) * m, y + size - (r + quiet + 1) * m, m, m, stroke=0, fill=1)
    c.restoreState()


# ---------------------------------------------------------------- the book
class Book:
    def __init__(self, pat_dir, qr, out_dir, bonus_dir=None):
        self.out = Path(out_dir)
        self.out.mkdir(parents=True, exist_ok=True)
        self.cache = self.out / ".prepared"
        self.cache.mkdir(exist_ok=True)
        self.urls = qr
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
        P.append(("thanks", None))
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
        if LANG != "en":
            name = name.replace(".pdf", f"_{LANG.upper()}.pdf")
        self.plan()
        c = canvas.Canvas(str(self.out / name), pagesize=(W, H), initialFontName="Serif")
        c.setTitle(TITLE)
        c.setAuthor(AUTHOR or TITLE)
        scratch = canvas.Canvas(io.BytesIO(), pagesize=(W, H), initialFontName="Serif")
        for i, (k, v) in enumerate(self.pages, 1):
            draw = (lambda pg, k=k, v=v: getattr(self, "p_" + k)(pg, v) if v is not None else getattr(self, "p_" + k)(pg))
            # longer translations: shrink the text a little on any page that would not fit
            for scale in TEXT_SCALES:
                set_text_scale(scale)
                trial = Page(scratch, i)
                draw(trial)
                if getattr(trial, "overflow", 0) == 0:
                    break
            pg = Page(c, i)
            draw(pg)
            set_text_scale(1.0)
            if getattr(pg, "overflow", 0):
                print(f"WARNING: page {i} overflows by {pg.overflow:.0f}pt")
            elif scale < 1:
                print(f"note: page {i} text set at {scale:.0%}")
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

    def p_copyright(self, pg, at_y=True, style="small"):
        if at_y:
            pg.y = H * 0.45
        txt = [
            T('<b>{0}</b>').format(TITLE),
            T('Copyright © {0}{1}. All rights reserved.').format(YEAR, ' ' + AUTHOR if AUTHOR else ''),
            T("You may trace, transfer and burn the patterns in this book for personal projects and for gifts, "
            "and you may sell items you burned yourself by hand. You may not copy, share, sell or give away the patterns "
            "or the digital files, in print or digital form."),
            T("<b>Safety notice.</b> Wood burning uses tools that get extremely hot and produces smoke. Always "
            "follow the instructions that came with your tool, work in a ventilated area and keep tools away "
            "from children. The author is not responsible for any injury or damage that results from the use "
            "of the information in this book."),
        ]
        for t in txt:
            pg.para(t, style, gap=8)

    def p_freepdf(self, pg):
        # page 2: copyright and use, then where to find the download codes
        pg.h1(T("Copyright and use"))
        self.p_copyright(pg, at_y=False, style="body")
        pg.y -= 6
        pg.tipbox(T("Digital version + {0} bonus designs").format(len(self.bonus)),
                  T("Every pattern in this book is also available as a <b>printable PDF</b>, plus {0} bonus designs "
                    "that are not printed in this book. Print a pattern at any size, as many times as you like, and keep "
                    "this book whole. <b>The download codes are on the last page of this book (page {1}).</b>"
                    ).format(len(self.bonus), len(self.pages)))
        pg.tipbox(T("Printing tips"), T("Print on plain paper at 100% (\"actual size\") for the size shown in the book. "
                  "To fit a smaller or larger board, use the scale setting of your printer or a copy shop: "
                  "80% for a smaller piece, 120 to 150% for a bigger one. Measure your board first, then choose the size."))
        pg.footer()

    def p_contents(self, pg):
        pg.h1(T("Contents"))
        w = self.where
        rows = [
            (T("How to use this book"), w["howto"]),
            (T("Part 1: Beginner guide"), None),
            (T("What you need"), w["tools"]), (T("Safety first"), w["safety"]), (T("Choosing your wood"), w["wood"]),
            (T("Preparing the surface"), w["prep"]), (T("Transferring a pattern"), w["transfer"]),
            (T("Heat, speed and pressure"), w["heat"]), (T("Six techniques to master"), w["techniques"]),
            (T("Building tone: light to dark"), w["tone"]), (T("Your first burn, step by step"), w["firstburn"]),
            (T("Fixing mistakes"), w["mistakes"]), (T("Finishing and sealing"), w["finish"]),
            (T("Part 2: Practice pages"), w["practice_lines"]),
            (T("Part 3: The patterns"), None),
            (T('Patterns 1 to {0}, each with its Burn Guide').format(len(self.items)), w["guide"]),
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
        pg.h1(T("How to use this book"))
        pg.para(T("This book is made for people who have never held a wood burning pen, and for those who want "
                "to get better. It has three parts:"))
        pg.bullets([
            T("<b>Part 1, the beginner guide</b>, explains tools, wood, safety, transferring and the six techniques "
            "you need. Read it once before you start; come back to it any time."),
            T("<b>Part 2, practice pages</b>, are drills you transfer to scrap wood to learn control and tone."),
            T('<b>Part 3, {0} patterns</b>, each marked Easy, Medium or Advanced with dots. Every pattern has its own <b>Burn Guide</b> on the facing page: time, wood size, which tips to use, step-by-step instructions, a pro tip, and space for your own notes and heat settings.').format(len(self.items)),
        ])
        pg.y -= 4
        pg.para(T("<b>Difficulty</b>"), "h2")
        for lvl in LEVELS:
            info = LEVEL_INFO[lvl]
            dots(pg.c, pg.x0 + 4, pg.y - 7, info["dots"])
            pg.para(T('<b>{0}</b>: {1}').format(LV(lvl), info['intro']), x=pg.x0 + 42, w=pg.w - 42, gap=8)
        pg.y -= 4
        pg.para(T("<b>About the shading in the patterns</b>"), "h2")
        pg.para(T("The patterns are drawn the way they will be burned: dots (stippling), lines (hatching) and short "
                "strokes. You do not need to transfer every dot. Transfer the outlines and the main shadow edges, "
                "then keep the book open next to your board and copy the shading by eye."))
        pg.tipbox(T("Start here"), T("Burn two or three Easy patterns before you try a Medium one, even if you have some "
                  "experience. Every pen, tip and piece of wood behaves a little differently, and easy patterns "
                  "teach you how yours behaves."))
        pg.footer()

    def p_tools(self, pg):
        pg.h1(T("What you need"), T("Part 1 · Beginner guide"))
        pg.para(T("<b>The burner</b>"), "h2")
        pg.table([
            [T("Type"), T("What it is"), T("Good for")],
            [T("Solid-point pen"), T("Looks like a soldering iron. Screw-in brass tips. Often one fixed heat or a simple dial."),
             T("Low-cost start, bold lines, lettering, gourds.")],
            [T("Wire-nib burner"), T("A control box with a heat dial and light pens with thin wire tips. Heats and cools in seconds."),
             T("Fine detail, shading, everything in this book. Recommended.")],
        ], [0.22, 0.48, 0.30])
        pg.para(T("<b>The tips you will use most</b>"), "h2")
        pg.table([
            [T("Tip"), T("Shape"), T("Use it for")],
            [T("Writing / ball tip"), T("A small round ball or loop"), T("Outlines, lettering, stippling, smooth curves in any direction.")],
            [T("Shading tip"), T("A flat spoon or paddle"), T("Soft, even tone over larger areas.")],
            [T("Skew / knife tip"), T("A thin angled blade"), T("Crisp straight lines, fur and feather strokes, fine detail.")],
            [T("Universal tip"), T("A wedge (solid-point pens)"), T("Lines with the edge, shading with the flat side.")],
        ], [0.25, 0.30, 0.45])
        pg.para(T("<b>Other supplies</b>"), "h2")
        pg.bullets([
            T("Wood: basswood rounds or boards (see page %d).") % self.where["wood"],
            T("Sandpaper in 220 and 320 or 400 grit, and a soft brush or cloth for dust."),
            T("Graphite transfer paper (not carbon paper), a pencil, painter's tape and a ballpoint pen."),
            T("A kneaded or white eraser to remove pencil lines after burning."),
            T("Needle-nose pliers to change hot tips, and a small fan or open window for ventilation."),
            T("Fine sandpaper (600 grit or finer) or a leather strop to keep tips clean."),
        ], "small", gap=3)
        pg.footer()

    def p_safety(self, pg):
        pg.h1(T("Safety first"))
        pg.para(T("A wood burning tip reaches several hundred degrees. A few simple habits keep you safe:"))
        pg.bullets([
            T("<b>Always use the stand.</b> Put the pen in its stand every time you stop, even for a second."),
            T("<b>Ventilate.</b> Work near an open window or let a small fan blow the smoke away from your face, "
            "not toward it. Take breaks."),
            T("<b>Burn only natural wood.</b> Never burn painted, varnished, pressure-treated wood, MDF, "
            "particleboard or plastic. They give off harmful fumes."),
            T("<b>Change tips safely.</b> Turn the unit off and use pliers. Tips stay hot for a while."),
            T("<b>Protect your table.</b> Work on a heat-resistant surface and keep paper and cloth away from the stand."),
            T("<b>Unplug when done</b> and store the burner out of reach of children and pets."),
            T("<b>Watch your hand.</b> Hold the pen by the grip, not near the tip. Some pens get warm with long use: "
            "rest and let it cool."),
        ], gap=6)
        pg.tipbox(T("Comfort tip"), T("Rest your hand on a folded paper towel while you work. It keeps sweat and skin oils "
                  "off the wood, which can cause blotchy burning, and it protects your finished areas."))
        pg.para(T("<b>Before every session</b>"), "h2")
        pg.bullets([T("Window open or fan on"), T("Stand in place, cord out of the way"), T("Pliers and a cleaned tip ready"),
                    T("Scrap wood ready for a test burn"), T("Tea or water out of elbow reach")], mark='<font name="Sym">☐</font>', gap=3)
        pg.footer()

    def p_wood(self, pg):
        pg.h1(T("Choosing your wood"))
        pg.para(T("The right wood makes burning easy. Look for wood that is light in color, smooth, with fine and even grain."))
        pg.table([
            [T("Wood"), T("How it burns"), T("Rating for beginners")],
            [T("Basswood (linden)"), T("Soft, pale, very even grain. Burns smooth and predictable. Rounds with bark are easy to find."), T("5 of 5: best choice")],
            [T("Birch plywood"), T("Pale and smooth, cheap, good for practice. The thin top layer can burn through if you press hard."), T("4 of 5: great for practice")],
            [T("Poplar"), T("Light and fairly even, but may have green or grey streaks."), T("3 of 5: good")],
            [T("Maple"), T("Hard and very pale. Needs more heat and patience, gives crisp detail."), T("3 of 5: for later")],
            [T("Pine"), T("Soft and hard rings side by side and sticky resin. Lines wander and smoke."), T("1 of 5: avoid at first")],
            [T("Oak, ash"), T("Open grain with deep pores. Fine lines skip."), T("1 of 5: avoid at first")],
        ], [0.22, 0.53, 0.25])
        pg.para(T("<b>Other surfaces you can burn</b>"), "h2")
        pg.para(T("Cork coasters, natural leather (vegetable-tanned only), dried gourds, unfinished wooden spoons and "
                "cutting boards (burn on the back, not the cutting side), and thick watercolor paper."))
        pg.tipbox(T("Choosing a board"), T("Hold the board flat to a window and look across it. Pick one without dark "
                  "streaks, cracks or knots in the area where your design will go. Check the size you need on each "
                  "pattern's Burn Guide."))
        pg.para(T("<b>Where to find wood</b>"), "h2")
        pg.para(T("Craft stores and online shops sell basswood rounds (\"live edge\" slices with bark) and smooth "
                "basswood boards in many sizes. Hardware stores sell birch plywood: ask for a cabinet grade with a "
                "smooth face. Buy a few extra small pieces for testing."), "small")
        pg.footer()

    def p_prep(self, pg):
        pg.h1(T("Preparing the surface"))
        pg.para(T("Smooth wood is the secret to clean lines. On rough wood the tip catches and skips."))
        pg.numbered([
            T("<b>Sand with the grain</b> using 220 grit on a sanding block. Use light, even strokes."),
            T("<b>Finish with 320 or 400 grit</b> until the surface feels silky."),
            T("<b>Optional, for the smoothest surface:</b> wipe the board with a damp cloth, let it dry, and sand "
            "lightly again. This removes fibers that would stand up later."),
            T("<b>Remove all dust</b> with a soft brush or a dry cloth."),
            T("<b>Check under side light.</b> Hold a lamp low to the side. Scratches and bumps cast shadows: sand them out now."),
            T("<b>Test on the back.</b> Burn a few lines on the back or the edge to feel how this piece of wood reacts."),
        ], gap=8)
        pg.tipbox(T("Plan the placement"), T("Lay a paper copy of the pattern on the board before transferring. Move it "
                  "around until it sits well, away from knots and cracks, and with room for a hanging hole or a "
                  "name if you want one."))
        pg.para(T("<b>Keep it clean</b>"), "h2")
        pg.para(T("Wash your hands before you start, and avoid hand cream. Graphite smudges can be lifted with a "
                "kneaded eraser before burning; once burned over, they stay. Store prepared boards flat in a dry place."), "small")
        pg.footer()

    def p_transfer(self, pg):
        pg.h1(T("Transferring a pattern"))
        pg.para(T("You only need to transfer <b>outlines and the main shadow edges</b>. Shading is added by eye."))
        transfer_diagram(pg.c, pg.x0 + 10, pg.y - 1.35 * inch, pg.w * 0.6, 1.3 * inch)
        pg.y -= 1.5 * inch
        pg.para(T("<b>Method 1: graphite transfer paper</b> (easiest)"), "h2")
        pg.numbered([
            T("Tape the pattern to the board along the top edge only, so it works like a hinge."),
            T("Slide graphite paper, dark side down, under the pattern."),
            T("Trace the lines with a ballpoint pen and light pressure. Lift a corner now and then to check."),
        ], "small", gap=3)
        pg.para(T("<b>Method 2: pencil rub-on</b> (no special paper)"), "h2")
        pg.numbered([
            T("Turn the printed pattern over and cover the back of the lines with a soft pencil (2B to 6B)."),
            T("Tape it face up on the board and trace the lines. The graphite on the back transfers to the wood."),
        ], "small", gap=3)
        pg.para(T("<b>Method 3: heat transfer</b> (for solid-point pens)"), "h2")
        pg.para(T("Print a <b>mirrored</b> copy on a laser printer (inkjet does not work). Tape it face down and rub "
                "it with a transfer tip at low heat; the toner melts onto the wood. Practice on scrap first."), "small")
        pg.tipbox(T("Avoid carbon paper"), T("Office carbon paper leaves waxy ink that does not erase and can bleed into "
                  "the wood when heated. Use graphite paper and erase leftover lines after burning."))
        pg.table([[T("Which method?"), T("Best when")],
                  [T("Graphite paper"), T("You are starting out, or the wood is light in color. Fast and clean.")],
                  [T("Pencil rub-on"), T("You have no transfer paper, or the pattern is small.")],
                  [T("Heat transfer"), T("You use a solid-point pen and want very precise lines.")]], [0.3, 0.7])
        pg.footer()

    def p_heat(self, pg):
        pg.h1(T("Heat, speed and pressure"))
        pg.para(T("How dark a mark gets depends on three things. Learn to control them and you can burn anything:"))
        pg.bullets([
            T("<b>Heat:</b> higher heat burns darker, but too much heat makes halos and rough lines."),
            T("<b>Speed:</b> moving slowly burns darker, moving quickly burns lighter. Speed is your main control."),
            T("<b>Pressure:</b> press lightly, like writing with a soft pencil. Let the heat do the work. Pressing "
            "hard digs grooves and bends wire tips."),
        ], gap=6)
        pg.para(T("<b>Starting settings</b> (wire-nib burner with a 1 to 10 dial)"), "h2")
        pg.table([
            [T("Goal"), T("Heat"), T("Speed"), T("Tip")],
            [T("Very light tone"), T("2 to 3"), T("Fast"), T("Shading tip")],
            [T("Light to medium shading"), T("3 to 5"), T("Medium"), T("Shading tip")],
            [T("Outlines"), T("4 to 6"), T("Steady"), T("Writing tip")],
            [T("Dark accents"), T("6 to 7"), T("Slow"), T("Writing or shading tip")],
            [T("Fine fur and feather strokes"), T("4 to 6"), T("Quick flicks"), T("Skew tip")],
        ], [0.36, 0.17, 0.2, 0.27])
        pg.para(T("Every burner, tip and board is different, so these are only starting points. Test on scrap from "
                "the same board and write your best settings in the <b>Burn notes</b> on each pattern's guide page."), "small")
        pg.tipbox(T("Layers beat heat"), T("For a dark area, make several light passes instead of one hot, slow pass. "
                  "Layers give a smooth, rich tone. One hot pass gives a scorched, uneven patch that is hard to fix."))
        pg.footer()

    def p_techniques(self, pg):
        pg.h1(T("Six techniques to master"))
        pg.para(T("Every pattern in this book is made from these six marks. The light-to-dark swatches show how each one builds tone."))
        c = pg.c
        items = [
            (T("Line work"), T("Thin, medium and bold lines. Vary the weight: bold for outer edges, thin for details."), line_weights),
            (T("Stippling"), T("Dots made by touching and lifting the writing tip. More dots, closer together, make darker tones. Great for skies and soft shadows."), lambda c, x, y, w, h: stipple(c, x, y, w, h, 2, 0.05, 0.95)),
            (T("Hatching"), T("Parallel lines. Closer lines give darker tones. Follow the shape of the object."), lambda c, x, y, w, h: hatch(c, x, y, w, h)),
            (T("Crosshatching"), T("A second layer of lines crossing the first. Used for the deepest shadows."), lambda c, x, y, w, h: hatch(c, x, y, w, h, cross=True)),
            (T("Pull strokes"), T("Short strokes that start dark and flick out light. Lift the pen while still moving. For fur, feathers, grass and hair."), pull_strokes),
            (T("Scumbling"), T("Tiny overlapping circles. Gives a soft, rough texture for stone, bark, seeds and backgrounds."), scumble),
        ]
        sw, sh = 2.3 * inch, 1.2 * inch
        for title, text, fn in items:
            y0 = pg.y - sh
            frame(c, pg.x0, y0, sw, sh)
            fn(c, pg.x0 + 2, y0 + 2, sw - 4, sh - 4)
            save = pg.y
            pg.para(T('<b>{0}</b>').format(title), "h2", x=pg.x0 + sw + 16, w=pg.w - sw - 16, gap=1)
            pg.para(text, "small", x=pg.x0 + sw + 16, w=pg.w - sw - 16)
            pg.y = min(pg.y, save - sh) - 12
        pg.footer()

    def p_tone(self, pg):
        pg.h1(T("Building tone: light to dark"))
        pg.para(T("A burn looks three-dimensional when it has a full range of tones: bare-wood highlights, soft "
                "middle tones and a few deep darks. A <b>value scale</b> is your map:"))
        value_scale(pg.c, pg.x0 + 10, pg.y - 0.9 * inch, pg.w - 20, 0.85 * inch)
        pg.y -= 1.25 * inch
        pg.numbered([
            T("<b>Decide where the light comes from</b> before you start (usually the top left). Shadows fall on the opposite side."),
            T("<b>Save the highlights.</b> Bare wood is your brightest white. Once it is burned, it cannot be made lighter, so leave highlights untouched from the start."),
            T("<b>Build up slowly.</b> Shade the whole shadow area with one light layer, then add a second layer to the darker part, and a third only to the darkest part."),
            T("<b>Blend the edges.</b> Finish each shaded area with a lighter, faster pass where it meets a lighter area, so there are no hard steps."),
            T("<b>Step back.</b> Look at your piece from two meters away every 20 minutes. Tone is easier to judge from a distance."),
        ], gap=7)
        pg.tipbox(T("Squint test"), T("Half-close your eyes and compare your board to the pattern. Squinting hides the "
                  "detail and shows only light and dark, so you will quickly see which areas need another layer."))
        pg.footer()

    def p_firstburn(self, pg):
        pg.h1(T("Your first burn, step by step"))
        pg.para(T("We suggest the <b>Monarch on Milkweed</b> (pattern 5) as a first project. Plan about an hour."))
        pg.numbered([
            T("<b>Prepare.</b> Sand a small basswood round and remove the dust. Open a window."),
            T("<b>Transfer</b> the outline with graphite paper. Erase any smudges with a kneaded eraser."),
            T("<b>Warm up.</b> Fit the writing tip, set the heat to about 4 and burn a few lines and dots on scrap or on the back."),
            T("<b>Hold the pen like a pencil</b>, a little further back than usual. Rest your hand on a paper towel."),
            T("<b>Burn the outlines.</b> Start moving before the tip touches the wood and keep moving as you lift it, "
            "like a plane landing and taking off. This avoids dark dots at the start and end of each line."),
            T("<b>Turn the board, not your hand.</b> Always pull the pen toward you in a comfortable direction."),
            T("<b>Burn with the grain when you can.</b> Going across the grain the tip bumps over hard rings; slow down a little there."),
            T("<b>Add shading</b> with the shading tip at low heat, close to the body, fading out toward the wing edges."),
            T("<b>Clean the tip</b> every few minutes: let it cool a moment and wipe it on fine sandpaper or a leather strop. A dirty tip burns unevenly."),
            T("<b>Let it cool, erase</b> the leftover pencil lines and admire your first burn!"),
        ], "small", gap=5)
        pg.y -= 6
        stroke_ends(pg.c, pg.x0, pg.y - 1.2 * inch, pg.w, 1.2 * inch)
        pg.y -= 1.35 * inch
        pg.footer()

    def p_mistakes(self, pg):
        pg.h1(T("Fixing mistakes"))
        pg.para(T("Everyone makes mistakes. Most of them can be fixed or hidden:"))
        pg.table([
            [T("Problem"), T("Why it happens"), T("How to fix it")],
            [T("Dark dots at the start or end of lines"), T("The tip rested on the wood before moving or after stopping."), T("Touch down and lift off while moving. Practice on scrap.")],
            [T("Line is too dark or wide"), T("Heat too high or moving too slowly."), T("Scrape lightly with a craft knife blade held flat, then sand with fine paper.")],
            [T("Line is uneven or shaky"), T("Wrist too stiff, or going against a hard grain ring."), T("Move from the elbow, turn the board, slow down across the grain.")],
            [T("Shading is blotchy"), T("Too much heat, dirty tip, or hand oils on the wood."), T("Lower the heat, clean the tip and add more light layers.")],
            [T("Halo of brown around a line"), T("Heat too high for this wood."), T("Turn the heat down. Light halos sand away.")],
            [T("Pencil lines will not erase"), T("Graphite was pressed in or burned over."), T("Use a kneaded eraser, then sand very lightly with 400 grit.")],
            [T("Wire tip bends or stops heating"), T("Pressing too hard, or the tip is loose."), T("Press lightly. Check the screw contacts and replace worn tips.")],
        ], [0.27, 0.34, 0.39])
        pg.tipbox(T("When it can't be fixed"), T("Change the design instead. A dark spot can become a shadow, a leaf, a "
                  "knot in the wood or a few extra stars. Nobody but you knows what the pattern looked like."))
        pg.footer()

    def p_finish(self, pg):
        pg.h1(T("Finishing and sealing"))
        pg.para(T("A finish protects your work and makes the burned tones look richer."))
        pg.numbered([
            T("<b>Erase</b> any transfer lines and sand the unburned areas very lightly with 400 grit. Brush off the dust."),
            T("<b>Optional color:</b> add watercolor, watercolor pencils or thinned acrylics now, before sealing."),
            T("<b>Seal</b> with one of the finishes below. Test on scrap first: some finishes darken the wood."),
            T("<b>Add a hanger</b> on the back (a sawtooth hanger or a drilled hole with a ribbon) once it is dry."),
        ], gap=6)
        pg.table([
            [T("Finish"), T("Look"), T("Best for")],
            [T("Clear matte or satin spray"), T("Natural, does not yellow much"), T("Wall art, plaques, ornaments. Use thin coats.")],
            [T("Danish oil or tung oil"), T("Warm, deepens the wood color"), T("Boards, boxes, rustic pieces.")],
            [T("Beeswax or furniture wax"), T("Soft, natural sheen"), T("Spoons and items that are handled often.")],
            [T("Spar urethane"), T("Glossy, very tough"), T("Outdoor signs.")],
        ], [0.3, 0.32, 0.38])
        pg.para(T("<b>Gift ideas</b>"), "h2")
        pg.para(T("House signs with a family name (see the frame patterns), coasters, recipe boards, keepsake boxes, "
                "Christmas ornaments on small rounds, pet memorial plaques, bookmarks on thin veneer, and "
                "personalized wedding or birth signs."), "small")
        pg.para(T("<b>Caring for burned pieces</b>"), "h2")
        pg.para(T("Keep finished pieces out of strong direct sunlight: over the years, sun fades burned tones and "
                "yellows the wood. Dust with a soft dry cloth. Burned kitchen items should be hand-washed and "
                "oiled now and then, never put in the dishwasher."), "small")
        pg.footer()

    # ------------------------------------------------ practice
    def p_practice_lines(self, pg):
        pg.h1(T("Practice: line control"), T("Part 2 · Practice pages"))
        pg.para(T("Transfer this page to a scrap board and burn over the grey lines. Try each row at three heat "
                "settings. Aim for even lines with clean ends."), "small")
        c = pg.c
        c.setStrokeColor(Color(0.6, 0.6, 0.6))
        c.setLineWidth(0.8)
        x0, x1 = pg.x0 + 10, pg.x1 - 10
        rows_y = [pg.y - 34 - i * 66 for i in range(9)]
        labels = [T("Straight lines"), T("Long curves"), T("Waves"), T("Zigzag"), T("Loops"), T("Circles"),
                  T("Dots in a row"), T("Short flicks"), T("Spirals")]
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
        pg.h1(T("Practice: tones and textures"))
        pg.para(T("Transfer the boxes to scrap wood. Fill each value scale from white to darkest using only the "
                "technique named. Compare them: which one gives you the smoothest steps?"), "small")
        c = pg.c
        for name in [T("Shading tip (smooth)"), T("Stippling"), T("Hatching"), T("Crosshatching")]:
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
        c.drawString(pg.x0, pg.y - 10, T("TEXTURE SAMPLER"))
        pg.y -= 16
        bw = (pg.w - 20) / 3
        for row in ([T("Fur (pull strokes)"), T("Feathers"), T("Tree bark")], [T("Stone (scumbling)"), T("Water"), T("Grass")]):
            for i, lab in enumerate(row):
                x = pg.x0 + i * (bw + 10)
                frame(c, x, pg.y - 1.15 * inch, bw, 1.15 * inch)
                c.setFont("Sans", 8)
                c.drawString(x + 4, pg.y - 1.15 * inch + 4, lab)
            pg.y -= 1.15 * inch + 10
        pg.footer()

    def p_heatlog(self, pg):
        pg.h1(T("My heat test chart"))
        pg.para(T("Burn a short line at each heat setting and speed on scrap from your board. Note what you see "
                "(light, medium, dark, too hot). Do this once for each new type of wood or tip."), "small")
        rows = [[T("Wood / tip:"), T("Fast"), T("Medium"), T("Slow")]] + [[T('Heat {0}').format(h), "", "", ""] for h in range(2, 9)]
        for k in range(2):
            pg.table(rows, [0.31, 0.23, 0.23, 0.23], gap=6)
            pg.y -= 10
        pg.para(T("<b>My favourite settings</b>"), "h2")
        pg.write_lines(5, gap=26)
        pg.footer()

    # ------------------------------------------------ patterns
    def p_divider(self, pg, lvl):
        c = pg.c
        info = LEVEL_INFO[lvl]
        items = [i for i in self.items if i["level"] == lvl]
        c.setFont("Sans-B", 11)
        c.setFillColor(GREY)
        c.drawCentredString(W / 2, H * 0.62, T("PART 3 · THE PATTERNS"))
        c.setFont("Serif-B", 44)
        c.setFillColor(INK)
        c.drawCentredString(W / 2, H * 0.62 - 56, T('{0} Patterns').format(lvl))
        dots(c, W / 2 - 10, H * 0.62 - 82, info["dots"], r=5)
        pg.y = H * 0.62 - 104
        pg.para(T('Patterns {0} to {1}').format(items[0]['n'], items[-1]['n']), ParagraphStyle("pn", parent=S["center"], fontName="Sans", textColor=GREY),
                x=W / 2 - 2.5 * inch, w=5 * inch, gap=12)
        pg.para(info["intro"], "center", x=W / 2 - 2.5 * inch, w=5 * inch, gap=14)
        pg.para(T('Time per pattern: about {0} &nbsp;·&nbsp; Board size: {1}').format(info['time'], info['size']),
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
            c.drawCentredString(x + gw / 2, y + 4, T('page {0}').format(it['page']))

    def p_levelindex(self, pg, lvl):
        items = [i for i in self.items if i["level"] == lvl]
        pg.h1(T('{0} patterns at a glance').format(lvl))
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
        c.drawString(pg.x0, pg.y - 9, T('PATTERN {0} OF {1}  ·  BURN GUIDE').format(it['n'], len(self.items)))
        dots(c, pg.x1 - 26, pg.y - 6, info["dots"])
        c.setFont("Sans-B", 9.5)
        c.drawRightString(pg.x1 - 34, pg.y - 9, LV(it["level"]).upper())
        pg.y -= 18
        pg.para(it["title"], "h1", gap=4)
        c.setStrokeColor(INK)
        c.setLineWidth(1.2)
        c.line(pg.x0, pg.y, pg.x0 + 0.9 * inch, pg.y)
        pg.y -= 14
        # at a glance
        cells = [(T("TIME"), info["time"]), (T("BOARD SIZE"), info["size"]), (T("TIPS"), kind["nibs"]), (T("TECHNIQUES"), kind["tech"])]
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
        pg.para(T("Step by step"), "h2", gap=4)
        pg.numbered(kind["steps"], "small", gap=4)
        pg.y -= 2
        pg.tipbox(T("Pro tip for this pattern"), it["tip"], gap=12)
        # notes
        c.setFont("Sans-B", 9.5)
        c.setFillColor(INK)
        c.drawString(pg.x0, pg.y - 10, T("MY BURN NOTES"))
        pg.y -= 16
        c.setFont("Sans", 9)
        c.setFillColor(GREY)
        c.setStrokeColor(LIGHT)
        c.setLineWidth(0.6)
        fields = [(T("Date"), T("Wood")), (T("Board size"), T("Tips used")), (T("Heat: light"), T("medium / dark")), (T("Time spent"), T("Gift for"))]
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
        c.drawCentredString(W / 2, 0.42 * inch, f"{it['n']}  ·  {it['title']}  ·  {LV(it['level'])}")

    # ------------------------------------------------ back matter
    def p_index(self, pg, part):
        per = 33
        items = self.items[part * per:(part + 1) * per]
        if part == 0:
            pg.h1(T("Index of all patterns"))
        else:
            pg.y -= 6
        if items:
            self.thumb_grid(pg, items, 6, 6)
        pg.footer()

    def p_thanks(self, pg):
        pg.y = H - TOP_M - 6
        cx, cw = W / 2 - 2.6 * inch, 5.2 * inch
        pg.para(T("Thank you"), ParagraphStyle("ty", parent=S["h1"], alignment=TA_CENTER), x=cx, w=cw, gap=12)
        pg.para(T("We hope this book helps you create pieces you are proud of, and gifts people will keep for years."),
                "center", x=cx, w=cw, gap=8)
        pg.para(T("If it helped you, please consider leaving an honest review. Reviews help other beginners find "
                "the right book, and your feedback shapes the next edition."),
                "center", x=cx, w=cw, gap=8)
        pg.para(T("Happy burning!"), ParagraphStyle("hb", parent=S["center"], fontName="Serif-I", fontSize=15),
                x=cx, w=cw, gap=16)
        if self.urls:
            pg.y -= 4
            pg.para("<b>" + T("Digital version + {0} bonus designs").format(len(self.bonus)) + "</b>",
                    ParagraphStyle("qh", parent=S["h2"], alignment=TA_CENTER, fontSize=17, leading=21), x=cx, w=cw, gap=6)
            pg.para(T("Scan a code with your phone camera to download every pattern in this book, plus {0} bonus designs. "
                      "If the main download does not work, use the backup download.").format(len(self.bonus)),
                    "center", x=cx, w=cw, gap=14)
            qs = 2.1 * inch
            gap = (W - 2 * qs) / 3
            top = pg.y
            for i, (url, lab) in enumerate(zip(self.urls, (T("Main download"), T("Backup download")))):
                x = gap + i * (qs + gap)
                draw_qr(pg.c, url, x, top - qs, qs)
                pg.y = top - qs - 6
                pg.para("<b>" + lab + "</b>", ParagraphStyle("ql", parent=S["center"], fontSize=14, leading=18),
                        x=x - 0.3 * inch, w=qs + 0.6 * inch)
        pg.footer()

    def p_notes(self, pg):
        pg.h1(T("Notes"))
        n = int((pg.y - BOT_M - 10) // 24)
        pg.write_lines(n)
        pg.footer()

    # ------------------------------------------------ printable patterns pdf
    def build_printable(self, name="Printable_Patterns_and_Bonus_Designs.pdf"):
        """One download for every edition: the pages are pictures, so the only text is the number."""
        c = canvas.Canvas(str(self.out / name), pagesize=(W, H), initialFontName="Serif")
        c.setTitle("Printable patterns and bonus designs")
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
            c.drawCentredString(W / 2, 0.35 * inch, f"Bonus {str(it['n'])[1:]}" if str(it['n']).startswith('B') else str(it['n']))
            c.showPage()
        c.save()
        return self.out / name


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("patterns_folder")
    ap.add_argument("main_url", help="link for the main download QR code")
    ap.add_argument("backup_url", help="link for the backup download QR code")
    ap.add_argument("output_folder")
    ap.add_argument("bonus_folder", nargs="?")
    ap.add_argument("--lang", default="en", help="en (default), de, fr, it or es")
    ap.add_argument("--no-printable", action="store_true", help="only build the book interior")
    ap.add_argument("--harvest", help="write every English string to this JSON file (for translators)")
    a = ap.parse_args()
    set_language(a.lang)
    b = Book(a.patterns_folder, (a.main_url, a.backup_url), a.output_folder, a.bonus_folder)
    path, n = b.build()
    print(f"interior: {path} ({n} pages)")
    if not a.no_printable and a.lang == "en":   # the printable is the same for every language
        print(f"printable: {b.build_printable()}")
    if a.harvest:
        Path(a.harvest).write_text(json.dumps(list(SEEN), ensure_ascii=False, indent=1))
    if MISSING:
        print(f"WARNING: {len(MISSING)} strings have no {a.lang} translation:")
        for m in sorted(MISSING)[:40]:
            print("   ", m[:110])
