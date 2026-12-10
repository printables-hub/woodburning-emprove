# Book improvement plan: beat the competitor on reviews

Book reviewed: `KDP_PRINT_BOOK_PUBLISHER_INTERIOR.2.pdf` (release `a`), 133 pages, 8.5 x 11 with bleed.
Compared with: *North American Wildlife Pyrography* (tracing templates) and *Creative Pyrography for Absolute Beginners* (instruction book).

---

## 1. What the reviews are really saying

| What buyers wrote | What's actually in the book | Fix |
|---|---|---|
| "Dark book", "loads of darkness", "all too dark to see detail", "dark copy with barely any traceable lines" | **66 of 133 pages are solid black.** Every other page is a full black page. The designs are sepia "finished burn" pictures with heavy dark fills (measured: 60% ink, 34% solid black on the dog page). | Remove all black pages. Redraw every design as **clean black line art on white**, under 18% ink. |
| "These are not patterns or templates" | The images show finished wood rounds (burn marks, wood texture, brown tones). You can't trace a gradient. | Templates must be **outlines + light hatching only**. Optionally show the finished look as a small thumbnail. |
| "Not a fan of astrology and witches", "creepy", "not my taste" | 5 witch designs, all-seeing eye, potion bottles, hooded swordsman, forest ghost, masked hood, dagger, nude back figure. | Replace these with what sells: wildlife, flowers, pets, nature scenes, name plaques. |
| "Most templates are about the same" | Every design is inside the same circle frame. Duplicates: dragonfly x2 (p33 = p113), cabins x4, sun faces x3, mirror frames x2, tulips x2, owls x2, dragons x4. | Mix shapes (full scene, round, square, vertical, horizontal). No duplicates. |
| "Looking for a bit of instruction, there was none" | No title page, no contents, no how-to, no practice pages. | Add a short beginner section (the Quick Start proof is the start of this) and practice pages. |
| "You will have to destroy the book to obtain the full image" | Templates go into the gutter. | Single-sided templates with a safe inner margin, plus a **free printable PDF** via the QR code, announced on page 1. |
| "Not as described" | Listing promises templates; book delivers dark art prints. | Make the Amazon description match exactly what's inside (see section 5). |
| Also: page 19 is **empty** | A blank white page where a design should be. | Fill it or remove it. |
| (not in reviews yet, but it shows) | Every image is 1024 px = **~118 dpi** in print. KDP recommends 300 dpi. This is why lines look soft. | Generate at 4K in Nano Banana (or 2K + upscale). Need **at least 2250 px** for a 7.5-inch design. |

What buyers **liked**, so keep it: "good size patterns", "easy transfer", "loved the details", "beautiful designs", "perfect for beginners". Keep designs **full-page size** and keep detail, but in lines instead of dark fills.

## 2. Why the competitor gets better reviews

*North American Wildlife Pyrography* does four simple things:

1. **Pure black line art on white.** Their templates measure 13 to 21% ink. You can see every line through carbon paper.
2. **No dark pages.** The back of each template is a light "Notes & Burn Settings" page (design no., wood, tip, temperature for light/medium/dark shading, grid notes area).
3. **One clear theme** (North American animals) that matches the cover and the title.
4. **Full-page scenes with variety** (eagle over lake, bear by river, cougar on rock) instead of one repeated circle.

*Creative Pyrography for Absolute Beginners* wins on instruction: tools, safety, transferring, line work, shading, with photos. You don't need a 100-page manual, but **8 to 10 pages of instruction** answers the "no instruction" complaints.

## 3. The new book, page by page

Target: about 60 templates (38 kept and redrawn + 24 new), 8.5 x 11, ~140 pages.

1. **Title page** + copyright page.
2. **"Get your free printable PDF"** page with the QR code (so nobody has to cut the book).
3. **Contents** with difficulty for each design: Easy / Medium / Advanced.
4. **Beginner guide (8–10 pages)**: tools you need; safety; choosing and sanding wood; **3 ways to transfer a pattern** (graphite/carbon paper, pencil rub-on, heat transfer); tips and temperatures; line, hatching and stippling; your first burn step by step. Use the Quick Start proof text, but larger font (it's 7–8pt Helvetica now; use 11–12pt) and add a picture on every page.
5. **Practice pages (2–3)**: straight lines, curves, shading strips light→dark, circles.
6. **Templates, sorted Easy → Medium → Advanced.**
   - Right-hand page (odd): the template, full page, title + difficulty in small grey text at the bottom, 0.75 in inner margin.
   - Left-hand page (even): light **Notes & Burn Settings** page (no black). Optionally a small 2-inch "finished look" thumbnail.
7. **Index of designs** with small thumbnails.
8. **"Thank you / leave a review"** page.

Section 4 of `NANO_BANANA_PROMPTS.md` lists every design: keep, redraw or replace.

## 4. Priority order (do these first)

1. **Delete the 66 black pages.** Biggest single fix for "too dark".
2. **Replace the 16 witch/occult/creepy designs** and the 11 duplicates (list in the prompt file).
3. **Regenerate all designs as line art at 4K** with the master prompt.
4. **Run the checker** on every new image before it goes in:
   ```bash
   python3 improvement/check_templates.py path/to/new_images
   ```
   Everything should say `OK`. The current 60 redraws in release `fgf` all fail (too much ink, and only 1024 px).
5. Add the beginner guide, practice pages and notes pages.
6. Rewrite the Amazon description and title, then publish as a **new edition**. If possible, add new A+ content showing a template page and a notes page.

## 5. Amazon listing changes

- Title/subtitle should say **what it is**: e.g. *"Wood Burning Patterns for Beginners: 50 Easy-to-Trace Pyrography Templates – Animals, Flowers & Nature – Clean Line Art, Single-Sided, with Step-by-Step Beginner Guide"*.
- Bullet points: "clean black outlines, easy to see through transfer paper", "single-sided, cut out or download the free printable PDF", "Easy / Medium / Advanced labels", "includes beginner guide and practice pages", "notes & burn settings page for every design".
- Show real interior pages in the "Look inside" preview: the guide, a template, the notes page.
- Don't use words like "mystical" or "witch" in keywords unless the book is themed that way. Mismatched buyers leave low ratings.
