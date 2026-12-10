#!/usr/bin/env python3
"""Make one PNG per design: the old book image on top, its prompt written below.

Usage: python3 make_prompt_images.py <rendered_pages_dir> <output_dir>
"""
import sys
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
from make_prompt_pack import D, WHY, prompt_for  # noqa: E402

W = 1200
PAD = 50
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def make(page, n, src, out):
    name, action, level, _, _ = D[page]
    art = Image.open(src / f"p{page:03d}.png").convert("RGB")
    art.thumbnail((W - 2 * PAD, 1000))

    if action == "KEEP":
        head = "AI: REDRAW THE PICTURE ABOVE AS LINE ART"
        color = (27, 110, 46)
    else:
        head = "AI: MAKE A NEW DESIGN (ignore the picture above)"
        color = (179, 38, 30)
    body = prompt_for(page).replace("Use the attached image only as a reference",
                                    "Use the picture above only as a reference")
    body += " IMPORTANT: Do not copy this written text or the picture's labels into the new image."

    f_head = ImageFont.truetype(BOLD, 26)
    f_body = ImageFont.truetype(FONT, 24)
    f_small = ImageFont.truetype(FONT, 20)
    lines = textwrap.wrap(body, width=82)
    line_h = 33

    text_h = 50 + 40 + len(lines) * line_h + 60
    H = PAD + art.height + 40 + text_h
    canvas = Image.new("RGB", (W, H), "white")
    canvas.paste(art, ((W - art.width) // 2, PAD))

    d = ImageDraw.Draw(canvas)
    y = PAD + art.height + 25
    d.line([(PAD, y), (W - PAD, y)], fill=(180, 180, 180), width=2)
    y += 20
    d.text((PAD, y), f"#{n:02d}  Book page {page}  ·  {name}  ·  {level}", font=f_small, fill=(110, 110, 110))
    y += 34
    d.text((PAD, y), head, font=f_head, fill=color)
    y += 44
    for ln in lines:
        d.text((PAD, y), ln, font=f_body, fill=(20, 20, 20))
        y += line_h

    fn = out / f"{n:02d}_page{page:03d}_{name}.png"
    canvas.save(fn, optimize=True)
    return fn


def main(src, out):
    src, out = Path(src), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for n, page in enumerate(sorted(D), 1):
        make(page, n, src, out)
    print(f"made {len(D)} images in {out}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
