#!/usr/bin/env python3
"""Write ready-to-paste Nano Banana Pro prompts for every design in redesign/designs.csv.

    python3 tools/make_prompts.py      ->  redesign/NANO-BANANA-PROMPTS.md

Edit designs.csv (subject / details) and run this again to update the prompts.
The style text is the approved fine-line style of the "1000 Woodburning Templates" book.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "redesign" / "designs.csv"
OUT = ROOT / "redesign" / "NANO-BANANA-PROMPTS.md"

STYLE = {
    "FINE": (
        "Style exactly like the attached reference image: high-end fine-line tattoo art and vintage botanical "
        "illustration. Clean, confident black outlines of medium weight (bold enough to trace and burn, never "
        "hairline-thin), light and airy, lots of clean white space. Shading only with black marks: light stippled "
        "dots and a few short hatching strokes on the shadow side, light coming from the upper left; the lit side "
        "stays clean white. Small solid black accents only for pupils (with a white highlight) and the deepest "
        "shadow pockets. Realistic proportions, elegant, never cartoon. Detail only where it matters: {details}; "
        "the rest is defined by clean contour lines."
    ),
    "CUTE": (
        "Style: a charming, simple storybook line drawing, matching the line quality of the attached reference "
        "image. Clean, confident black outlines of medium weight, big open shapes, easy for a beginner to trace "
        "and burn. Only a little shading: a few stippled dots on the shadow side, light coming from the upper left. "
        "Detail only where it matters: {details}."
    ),
}

RULES = (
    "Mostly white: about 10 to 20 percent black. NO wood texture, NO wood background, NO brown, NO filled dark "
    "disc behind the design, NO dark night sky (show night only with a few small outlined stars and a thin moon), "
    "no large solid black areas, no grey, no colour, no gradients, no text, no letters, no numbers, no signature, "
    "no watermark. Pure black lines on a pure white background."
)

FORMAT = {
    "ROUND": (
        "FORMAT: square image at the highest resolution available. The whole design fits inside a circle with "
        "empty white corners, large and centred, nothing cut off, small white margin. Do not draw a wood slice, "
        "bark ring or thick border around it."
    ),
    "FRAME": (
        "FORMAT: square image at the highest resolution available. A round decorative frame: the large centre "
        "(at least half of the width) stays COMPLETELY EMPTY white space for a name or date, nothing inside it, "
        "no mirror, no glass. Empty white corners, nothing cut off."
    ),
    "FREE": (
        "FORMAT: portrait 3:4 image at the highest resolution available. One strong subject, large and centred, "
        "nothing cut off, small white margin, no circle or frame behind it."
    ),
}

INTRO = """# Nano Banana Pro prompts: new black & white designs

## Method A (recommended): redraw the old picture in the new style

Start a **new chat** in Gemini for every design and choose Nano Banana Pro. Attach **two images in this order**:
1. the old design from `book-designs.zip` (for example `page-003_mushroom-trio.png`)
2. `redesign/style-reference.png` (the fine-line stag)

Then paste this prompt. It is the same for every round design (pages 1 to 117):

```
I am attaching two images. Image 1 is my old wood burning design. Image 2 shows the style I want.
Redraw the design from image 1 as a brand-new black and white pyrography (wood burning) template in exactly the style of image 2.
KEEP from image 1: the same subject, the same pose, the same layout and the round shape.
TAKE from image 2: the style. Clean, confident black outlines of medium weight, light and airy, lots of white space. Light stippled dots and a few short hatching strokes only on the shadow side. Small solid black accents only for the pupils and the deepest shadows. Realistic and elegant, never cartoon.
REMOVE from image 1 everything that is not a line drawing: the wood texture, the brown and orange colours, the glow, the dark background, the dark night sky, the thick dark ring around the edge and all large black areas. Show a night sky only with a few small outlined stars.
The result must be mostly white (about 10 to 20 percent black) and easy for a beginner to trace and burn. Pure black lines on a pure white background. No grey, no colour, no gradients, no text, no signature.
FORMAT: square image at the highest resolution. The design fits inside a circle with empty white corners, nothing cut off.
```

For the seven black tattoo designs (pages 119 to 131), use the same prompt but change the last line to:
`FORMAT: portrait 3:4 image at the highest resolution, no circle. Replace the big solid black areas with outlines and light stippling.`

For the two mirror frames (pages 65 and 85), add:
`The centre must be completely EMPTY white space for a name: no mirror, no glass, nothing inside.`

**Fix it in the same chat** if the result is not right:
- still brown or wooden: `Remove all wood texture and colour. Only pure black lines on pure white.`
- too dark: `Too dark. Remove the big black areas, keep outlines and only a little stippling, about 15 percent black.`
- too faint: `Too faint to trace. Make the outlines thicker and add a bit more stippled shading on the shadow side.`
- changed too much: `Stay closer to image 1: the same pose and the same layout.`

Designs with no old picture (D10 Raven and Moon, D57 Moon Fox) and the tulip bouquet D50: use Method B below.

## Method B: text prompts (no old picture needed)

One prompt per design, in book order. Each prompt is complete: copy the whole grey box.
Use it for the new designs, or when Method A keeps coming out brown or too dark.

## How to make each design

1. Open Nano Banana Pro (Gemini app, "Create image", or Google Flow).
2. **Attach `redesign/style-reference.png`** (the fine-line stag from the 1000 Templates book) as the style
   reference. Attach it every time, for every design.
3. Paste the prompt. Choose the **highest resolution** (2K or 4K) and the format the prompt names
   (square for round designs, 3:4 portrait for the last seven).
4. Pick the best result. It must be **mostly white** with clean black lines. Regenerate if it has a brown or wood
   background, a dark sky, grey shading or big black areas.
5. Save it with its number as the file name (for example `D01.png`) and upload it to the **`inbox/`** folder
   of this repo. I clean every file to pure black and white and check it is not too dark.

If a result is too dark, add this sentence at the start of the prompt and try again:
`IMPORTANT: the previous version was far too dark. Use much less black, more white space, lighter shading.`

If a result is too faint or thin, add:
`IMPORTANT: the previous version was too faint. Use thicker outlines and a little more stippled shading.`

## Changes from the old book

- Page 19 was an empty page: it gets a new design (D10 Raven and Moon).
- Page 113 was the same dragonfly as page 33: it gets a new design (D57 Moon Fox).
- Page 99 was a second tulip like page 49: it becomes a tulip bouquet (D50).
- Pages 65 and 85 (frames with a blue mirror) become name frames with an empty centre (D33, D43).
"""


def main():
    rows = list(csv.DictReader(open(CSV, newline="", encoding="utf-8")))
    parts = [INTRO, f"\n**{len(rows)} designs**\n"]
    for r in rows:
        what = "round wood slice or coaster" if r["format"] != "FREE" else "wooden board or plaque"
        prompt = (
            f"An elegant black and white illustration of {r['subject']}, made as a wood burning (pyrography) "
            f"template for a {what}. "
            + STYLE[r["style"]].format(details=r["details"]) + " " + RULES + " " + FORMAT[r["format"]]
        )
        parts.append(f"\n## {r['id']} · {r['title']}  (old page {r['old_page']})\n\n```\n{prompt}\n```\n")
    OUT.write_text("".join(parts), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} with {len(rows)} prompts")


if __name__ == "__main__":
    main()
