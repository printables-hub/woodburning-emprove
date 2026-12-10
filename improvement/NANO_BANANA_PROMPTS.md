# Prompt pack for Google Flow / Nano Banana

Use these to regenerate every template. Settings: **portrait 3:4, highest resolution (4K)**. If only 2K is available, upscale to at least 2250 px on the short side before putting it in the book.

After generating, run `python3 improvement/check_templates.py <folder>` and regenerate anything that doesn't say `OK`.

---

## 1. Master prompt (new design)

Replace `[SUBJECT]` and `[DETAIL LEVEL]`.

```
Pyrography tracing template of [SUBJECT].
Clean black ink line art on a pure white background, like a printed wood-burning pattern.
Crisp, continuous outlines: bold lines for the main shapes, thin lines for inner details.
Shading only with light, sparse hatching or small stipple dots, never solid fills.
[DETAIL LEVEL]
No solid black areas, no dark background, no grey wash, no gradients, no wood texture,
no brown or sepia color, no burn marks, no circular frame, no border, no text, no signature.
Subject centered and filling about 85% of the page, with clear white space around it.
High contrast, sharp lines, print-ready, black and white only, portrait 3:4.
```

`[DETAIL LEVEL]` options:
- **Easy:** `Simple design with few lines, large open shapes and almost no shading. Suitable for a first-time beginner.`
- **Medium:** `Moderate detail, clear outlines with some texture lines for fur, feathers or petals.`
- **Advanced:** `Rich detail with fine texture lines and hatching, but every area still clearly readable as lines.`

## 2. Redraw prompt (use with your old image as the reference)

Upload the old book image (or the release `fgf` version) as the reference, then:

```
Use the attached image only as a reference for the subject and composition.
Redraw it as a pyrography tracing template: clean black outlines on a pure white background.
Remove ALL wood texture, brown/sepia color, burn marks, glow, and dark backgrounds.
Remove the circular wooden frame; let the subject stand on white.
Turn every dark or shaded area into light hatching or stipple dots, so less than one fifth of the page is ink.
Keep the main details recognizable. No solid black fills, no text, no border.
High contrast, print-ready, black and white only, portrait 3:4.
```

If the result is still too dark, follow up in the same chat:
`Make it lighter: thinner lines, half as much hatching, no filled black shapes. Keep the outlines.`

## 3. Optional "finished look" thumbnail (for the notes page)

```
Photo of a finished wood-burned piece on a light basswood slice, showing [SUBJECT]
burned in warm brown tones with soft shading, natural daylight, plain light background, top view.
```

Keep this small (about 2 inches) on the left-hand page. It must never replace the line template.

---

## 4. Every design: keep, redraw or replace

Page numbers are from the current interior PDF.

### A. Keep and redraw as line art (38)

| Old page | Design | Level | Note |
|---|---|---|---|
| 1 | Luna moth | Easy | Good opener |
| 3 | Mushroom trio | Easy | |
| 5 | Cabin under the stars | Medium | Keep this cabin only |
| 9 | Swirl butterfly | Easy | |
| 11 | Lotus knot mandala | Medium | |
| 13 | Loyal dog | Medium | Pet lovers buy this |
| 17 | Sunburst butterfly | Medium | |
| 23 | Sailing ship | Advanced | |
| 25 | Enchanted forest path | Advanced | |
| 29 | Forest spirit (tree man) | Advanced | Make him friendly, not spooky |
| 31 | Mermaid | Medium | |
| 33 | Dragonfly | Easy | |
| 39 | Fox face | Medium | |
| 45 | Sun and moon | Medium | Keep one sun design here |
| 49 | Tulip | Easy | Keep one tulip |
| 51 | Bee | Easy | |
| 55 | Owl with halo | Medium | Keep one owl |
| 59 | Lotus face | Medium | |
| 61 | Bear | Medium | |
| 65 | Mirror frame | Easy | Turn into a **name plaque frame** (empty center to write a name) |
| 69 | Star mandala | Medium | |
| 71 | Eagle portrait | Medium | |
| 75 | Octopus | Medium | |
| 81 | Cat with stars | Medium | |
| 87 | Winged unicorn | Medium | |
| 89 | Moonlit village | Advanced | |
| 91 | Dragon | Advanced | Keep this dragon as the main one |
| 93 | Moon and stars mandala | Advanced | |
| 95 | Butterfly in bloom | Advanced | |
| 105 | Tree of life | Advanced | |
| 111 | Leaping stag | Medium | Drop the "celestial ibex" (p47), too similar |
| 115 | Tabby cat | Medium | |
| 119 | Bear silhouette | Easy | Already clean, just regenerate at 4K |
| 121, 123 | Two butterflies | Easy | Already clean, just regenerate at 4K |
| 125 or 127 | Lion | Advanced | Keep one lion |
| 129 | Eagle head | Easy | |
| 131 | Tribal dragon | Easy | |

### B. Remove: theme complaints ("witches", "creepy", "dark") (16)

p7 moon witch · p21 witch hat · p37 witch with starry hat · p43 little witch · p53 witch hat & broom · p27 all-seeing eye · p57 potion bottles · p67 hooded swordsman · p73 forest ghost · p79 dagger & star · p103 masked hood · p41 nude back figure · p77 chain knot · p35 crocodile eye · p101 dragon eye · p117 moonlit dead tree

### C. Remove: duplicates or near-duplicates (10, plus the second lion)

p113 dragonfly (same as p33) · p97 forest cabin · p109 starry village · p85 mirror frame 2 · p99 tulip 2 · p83 sunflower sun face · p63 sun face · p107 second owl · p47 celestial ibex · p15 dragon face (keep p91 dragon) · (also fix the **empty page 19**)

### D. New designs to add (paste into the master prompt as `[SUBJECT]`)

These match what buyers in this category want (animals, flowers, home and gift items) and give shape variety.

| # | `[SUBJECT]` | Level |
|---|---|---|
| 1 | a hummingbird sipping from trumpet flowers | Medium |
| 2 | a white-tailed deer buck standing in a forest clearing | Advanced |
| 3 | a sea turtle swimming, simple wave lines below | Easy |
| 4 | a horse head with flowing mane, side view | Medium |
| 5 | a rabbit sitting among wildflowers | Easy |
| 6 | a hedgehog with a few autumn leaves | Easy |
| 7 | a wolf sitting on a rock under a full moon, friendly calm expression | Medium |
| 8 | a single open rose with leaves | Easy |
| 9 | a sunflower with large petals and seed head | Easy |
| 10 | a bouquet of wildflowers and lavender tied with a ribbon | Medium |
| 11 | a lighthouse on rocks with gentle waves and seagulls | Medium |
| 12 | a rustic barn with a fence and a tree | Medium |
| 13 | a mountain lake with pine trees and a canoe | Advanced |
| 14 | a decorative wreath of leaves around an empty center space for a family name | Easy |
| 15 | an ornate monogram frame with an empty center for one initial | Easy |
| 16 | a dog paw print inside a heart, with small leaves | Easy |
| 17 | a cup of coffee with steam swirls and coffee beans | Easy |
| 18 | a pine branch with pinecones | Easy |
| 19 | oak leaves with acorns | Easy |
| 20 | a koi fish swimming with lotus pads | Medium |
| 21 | an elephant mother and baby, side view | Medium |
| 22 | a single feather with fine barbs | Easy |
| 23 | a cardinal bird on a snowy branch | Medium |
| 24 | a trout jumping out of a river with a fishing fly | Medium |

## 5. Quick checklist for each image before it goes in the book

- [ ] Black and white only, no brown or grey wash
- [ ] No solid black areas bigger than a fingertip
- [ ] No circle frame (unless it's meant to be a plaque)
- [ ] At least 2250 px on the short side
- [ ] `check_templates.py` says `OK`
- [ ] You could trace it through carbon paper in one sitting
