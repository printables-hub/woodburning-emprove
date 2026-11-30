# Redesign: fix the "designs print black" reviews

The book file is `KDP_PRINT_BOOK_PUBLISHER_INTERIOR.2.pdf` (release `a`, 133 pages).

![Old page vs new style](why-it-prints-black.png)

## What is wrong with the old book

| Problem | Details |
|---|---|
| Designs are **colour pictures of burned wood** | Brown wood, orange glow and dark burn marks. In black & white print the wood turns grey and the burns turn solid black. Measured as printed: **47 to 66 % solid black** per design (target: 10 to 20 %). |
| **Every second page is solid black** | 66 of the 133 pages are full black pages. |
| **Low resolution** | Each design is only 1024 × 1024 px, printed about 8.5 in wide = about **118 DPI**. KDP wants 300 DPI, so lines look soft and blurry. |
| Empty and duplicate pages | Page 19 is empty. Page 113 is the same dragonfly as page 33. |
| No text | No title, no instructions, no design names, no page numbers. |

## The fix

New designs in the approved fine-line style of the **1000 Woodburning Templates** book (the stag in
`style-reference.png`): pure black lines on white, mostly white, light stippled shading only.
Same 66 subjects as the old book, so buyers get the same designs, but now printable and traceable.

## Steps

1. **You:** make each design with Nano Banana Pro using `NANO-BANANA-PROMPTS.md` (Method A: attach the old picture from `book-designs.zip` and redraw it in the new style)
   (attach `style-reference.png` every time). Save as `D01.png` … `D66.png` and upload them to `inbox/`.
   You can upload in batches (for example 10 at a time).
2. **Claude:** runs `python3 tools/clean.py --sheet` to make each file pure black & white at 300 DPI
   (`designs/`) and to reject any that are too dark or too faint. Rejected ones go back to you with the fix.
3. **Claude:** builds the new interior PDF: the Beginner Quick Start guide at the front, one design per page
   with its name and level, a thin dashed circle for the edge of the wood slice, **white backs instead of
   black pages**, page numbers, and the QR code page at the end.

## Files

| File | What |
|---|---|
| `book-designs.zip` | All 65 old designs from the book, cut as squares (use them as image 1 in Method A) |
| `designs.csv` | All 66 designs: id, old page, title, format, subject, details. Edit here to change a design. |
| `NANO-BANANA-PROMPTS.md` | Ready-to-paste prompts. Rebuild after editing the CSV: `python3 tools/make_prompts.py` |
| `style-reference.png` | Style reference to attach in Nano Banana Pro |
| `../tools/clean.py` | Cleaning and darkness check for the uploaded images |
| `../inbox/` | Upload the Nano Banana images here |
