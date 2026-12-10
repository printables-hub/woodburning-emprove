#!/usr/bin/env python3
"""Build the per-image prompt pack from the rendered book pages.

Usage: python3 make_prompt_pack.py <rendered_pages_dir> <output_dir>
Rendered pages are named pNNN.png (book page number).
Writes: images + one prompt .txt per design, ALL_PROMPTS.txt, PROMPT_GUIDE.pdf
"""
import shutil
import sys
from pathlib import Path

STYLE = (
    "Style: clean black ink line art on a pure white background, like a printed wood-burning pattern. "
    "Bold continuous outlines for the main shapes, thin lines for inner details. "
    "Shading only with light, sparse hatching or small stipple dots, so less than one fifth of the page is ink. "
    "No solid black areas, no dark background, no grey wash, no gradients, no wood texture, "
    "no brown or sepia color, no glow, no burn marks, no text, no signature. "
    "{frame} High contrast, sharp lines, print-ready, black and white only, 4K, portrait 3:4."
)
NO_FRAME = "No circular frame or border: the subject stands on white, centered, filling about 85% of the page."
ROUND = "Keep the round shape of the design, with a single thin clean outline circle."

LEVEL = {
    "Easy": "Simple design with few lines and large open shapes, almost no shading, for a first-time beginner.",
    "Medium": "Moderate detail: clear outlines with some texture lines for fur, feathers or petals.",
    "Advanced": "Rich detail with fine texture lines and hatching, but every area still clearly readable as lines.",
}

REDRAW = ("Use the attached image only as a reference for the subject and composition. "
          "Redraw it as a pyrography tracing template. ")

# page: (name, action, level, frame_round, description)
# action: KEEP = upload old image + redraw prompt; REPLACE = new design, no reference image
D = {
    1: ("luna-moth", "KEEP", "Easy", False, "A luna moth seen from above with long trailing hind-wing tails, simple wing veins and eye spots, feathery antennae."),
    3: ("mushroom-trio", "KEEP", "Easy", False, "Three toadstool mushrooms of different heights growing from a mossy patch with a few grass blades. Show gills under the caps with simple lines and a few dots on the caps; no dark background."),
    5: ("cabin-under-the-stars", "KEEP", "Medium", False, "A small log cabin with a glowing window among pine trees on a snowy hill, a crescent moon and a few outlined stars above. The sky stays white: show stars as small outlined star shapes, not a black night sky."),
    7: ("moon-witch", "REPLACE", "Medium", False, "A hummingbird hovering and sipping from trumpet flowers, with a few leaves and vines."),
    9: ("swirl-butterfly", "KEEP", "Easy", False, "A butterfly with open wings decorated with flowing swirl and curl patterns, a few small dots and swirls around it."),
    11: ("lotus-knot-mandala", "KEEP", "Medium", True, "A symmetrical mandala of lotus petals and interlaced knot work, open line patterns with white space inside each petal."),
    13: ("loyal-dog", "KEEP", "Medium", False, "A front-facing portrait of a friendly Labrador/pit-bull-type dog with soft eyes. Fur shown with short directional strokes; the dark coat becomes light hatching, not solid black."),
    15: ("dragon-face", "REPLACE", "Advanced", False, "A white-tailed deer buck with full antlers standing in a forest clearing, ferns at its feet."),
    17: ("sunburst-butterfly", "KEEP", "Medium", False, "A butterfly with detailed wing patterns and a fan of thin sunburst rays behind it, a few small stars."),
    21: ("witch-hat", "REPLACE", "Easy", False, "A sea turtle swimming, with a simple patterned shell and a few gentle wave lines and bubbles."),
    23: ("sailing-ship", "KEEP", "Advanced", False, "A three-masted tall ship with full sails on rolling waves, rigging lines and a few seagulls. Waves drawn as curling lines, no dark sea."),
    25: ("enchanted-forest-path", "KEEP", "Advanced", False, "A winding path through an arch of tall trees with twisting roots and hanging branches, light coming from the far end. Trees drawn with bark lines, background left white."),
    27: ("all-seeing-eye", "REPLACE", "Medium", False, "A horse head with a long flowing mane, side view, gentle expression."),
    29: ("forest-spirit", "KEEP", "Advanced", False, "A kind, smiling old tree spirit with a long beard of roots and leafy branches for hair, friendly and gentle, not spooky."),
    31: ("mermaid", "KEEP", "Medium", False, "A mermaid swimming upward with flowing hair, scaled tail and fins, surrounded by curling wave swirls and a few bubbles."),
    33: ("dragonfly", "KEEP", "Easy", False, "A dragonfly seen from above with four open wings showing a simple vein pattern, slim segmented body."),
    35: ("crocodile-eye", "REPLACE", "Easy", False, "A rabbit sitting among wildflowers and grass, ears up."),
    37: ("witch-with-starry-hat", "REPLACE", "Easy", False, "A hedgehog walking with a few autumn leaves and a small mushroom beside it."),
    39: ("fox-face", "KEEP", "Medium", False, "A front-facing fox face with large pointed ears, fur shown with short lines, bright friendly eyes."),
    41: ("sun-goddess", "REPLACE", "Easy", False, "A single open rose with a stem and leaves."),
    43: ("little-witch", "REPLACE", "Easy", False, "A large sunflower with open petals and a seed head, two leaves on the stem."),
    45: ("sun-and-moon", "KEEP", "Medium", True, "A crescent moon with a calm face inside a round sun mandala of rays and simple patterns."),
    47: ("celestial-ibex", "REPLACE", "Medium", False, "A wolf sitting on a rock under a full moon, calm and friendly expression, pine trees behind. The moon is an outlined circle, the sky stays white."),
    49: ("sunburst-tulip", "KEEP", "Easy", False, "A single tulip with two leaves and a fan of thin sunburst rays behind it."),
    51: ("bee", "KEEP", "Easy", False, "A honeybee seen from above with open wings showing veins, striped body drawn as outlines, a few small dots around it. No dark background."),
    53: ("witch-hat-and-broom", "REPLACE", "Medium", False, "A bouquet of wildflowers and lavender tied with a ribbon bow."),
    55: ("owl-with-halo", "KEEP", "Medium", False, "A front-facing owl with spread wings and large round eyes, feathers drawn as layered scallop lines, a thin circle halo behind the head."),
    57: ("potion-bottles", "REPLACE", "Medium", False, "A lighthouse on rocks with gentle waves and a few seagulls."),
    59: ("lotus-face", "KEEP", "Medium", False, "A serene face with closed eyes emerging from the center of a large open lotus flower, petals drawn with simple vein lines."),
    61: ("moon-bear", "KEEP", "Medium", False, "A front-facing bear head with a small crescent moon on its forehead, fur shown with short strokes."),
    63: ("sun-face", "REPLACE", "Medium", False, "A rustic barn with a wooden fence and a leafy tree beside it."),
    65: ("mirror-frame", "KEEP", "Easy", True, "A decorative oval frame of leaves and scrolls with an EMPTY white center, so the reader can write a family name inside. Remove the mirror and all color."),
    67: ("hooded-swordsman", "REPLACE", "Advanced", False, "A mountain lake with pine trees on the shore, mountains behind and a canoe on the water."),
    69: ("star-mandala", "KEEP", "Medium", True, "A symmetrical star-shaped mandala with layered petals and simple geometric patterns, plenty of white space."),
    71: ("eagle-portrait", "KEEP", "Medium", False, "A front-facing bald eagle head and chest, feathers drawn as layered lines, sharp hooked beak."),
    73: ("forest-ghost", "REPLACE", "Easy", False, "A round wreath of leaves and small flowers with an EMPTY white center for a family name."),
    75: ("octopus", "KEEP", "Medium", False, "An octopus with curling tentacles spread out, suckers drawn as small circles, a few bubbles."),
    77: ("chain-knot", "REPLACE", "Easy", False, "A dog paw print inside a heart shape, with small leaves around it."),
    79: ("dagger-and-star", "REPLACE", "Easy", False, "A cup of coffee with steam swirls and a few coffee beans."),
    81: ("star-cat", "KEEP", "Medium", False, "A front-facing cat portrait with big eyes and whiskers, a few small stars around the head, fur drawn with short lines."),
    83: ("sunflower-sun-face", "REPLACE", "Easy", False, "A pine branch with two pinecones."),
    85: ("mirror-frame-2", "REPLACE", "Easy", True, "An ornate round monogram frame of vines with an EMPTY center for one initial letter."),
    87: ("winged-unicorn", "KEEP", "Medium", False, "A winged unicorn rearing up, flowing mane and tail, feathered wings, a few small stars."),
    89: ("moonlit-village", "KEEP", "Advanced", False, "A small village of cottages on rolling hills under a crescent moon and outlined stars. Keep the sky white; no black night."),
    91: ("dragon", "KEEP", "Advanced", False, "A dragon head and coiling neck in side view, horns, scales drawn as overlapping lines, open but not scary expression."),
    93: ("moon-and-stars-mandala", "KEEP", "Advanced", True, "A crescent moon and stars inside a detailed round mandala border of repeating patterns, open line work."),
    95: ("butterfly-in-bloom", "KEEP", "Advanced", False, "A butterfly resting among many flowers and leaves, each petal outlined with light vein lines."),
    97: ("forest-cabin", "REPLACE", "Easy", False, "Oak leaves with acorns on a small branch."),
    99: ("tulip-2", "REPLACE", "Medium", False, "A koi fish swimming between lotus pads, scales drawn as simple overlapping lines."),
    101: ("dragon-eye", "REPLACE", "Medium", False, "A mother elephant and baby elephant walking, side view."),
    103: ("masked-hood", "REPLACE", "Easy", False, "A single long feather with fine barbs."),
    105: ("tree-of-life", "KEEP", "Advanced", True, "A tree of life with spreading branches and roots that mirror each other inside a circle, leaves drawn as outlines."),
    107: ("owl-2", "REPLACE", "Medium", False, "A cardinal bird perched on a snowy branch with a few berries."),
    109: ("starry-night-village", "REPLACE", "Medium", False, "A trout jumping out of a river with a fishing fly above it and reeds on the bank."),
    111: ("leaping-stag", "KEEP", "Medium", False, "A stag leaping with antlers and legs stretched, a few leaves and grass lines below."),
    113: ("dragonfly-duplicate", "REPLACE", "Easy", False, "A squirrel sitting up and holding an acorn, bushy tail curled behind."),
    115: ("tabby-cat", "KEEP", "Medium", False, "A front-facing tabby cat portrait, tabby stripes drawn as light line strokes, not dark fills."),
    117: ("moonlit-tree", "REPLACE", "Medium", False, "A hot air balloon floating over rolling hills with a few clouds."),
    119: ("bear-silhouette", "KEEP", "Easy", False, "A front-facing bear head in bold tribal style. Turn the solid black areas into outlined shapes with white inside, so it can be traced."),
    121: ("butterfly-with-flowers", "KEEP", "Easy", False, "A butterfly with open wings and small flowers on each side. Wings drawn as outlined shapes, not filled black."),
    123: ("tribal-butterfly", "KEEP", "Easy", False, "A tribal-style butterfly with curling wing tips. Keep the shapes but draw them as outlines instead of solid black."),
    125: ("roaring-lion", "REPLACE", "Easy", False, "A mountain landscape with a rising sun, a few pine trees and a winding river."),
    127: ("lion", "KEEP", "Advanced", False, "A front-facing lion with a big flowing mane drawn as curling locks, calm strong expression."),
    129: ("eagle-head", "KEEP", "Easy", False, "A front-facing eagle head in bold tribal style with small flowers on top. Turn solid black areas into outlined shapes."),
    131: ("tribal-dragon", "KEEP", "Easy", False, "A coiled tribal-style dragon. Turn the solid black shapes into clean outlines with white inside."),
}

WHY = {
    7: "witch theme (reviews: 'creepy', 'not a fan of witches')", 21: "witch theme", 27: "occult eye (reviews: 'creepy')",
    35: "too dark and niche", 37: "witch theme", 41: "nude figure, not family friendly", 43: "witch theme",
    53: "witch theme", 57: "potion/occult theme", 67: "dark theme", 73: "ghost (reviews: 'creepy')",
    77: "abstract, buyers skip it", 79: "weapon/dark theme", 101: "too dark, 4th dragon", 103: "dark theme",
    117: "dead tree, gloomy", 15: "duplicate (4 dragons)", 47: "duplicate (2 stags)", 63: "duplicate (3 sun faces)",
    83: "duplicate (3 sun faces)", 85: "duplicate (2 mirror frames)", 97: "duplicate (4 cabins)", 99: "duplicate (2 tulips)",
    107: "duplicate (2 owls)", 109: "duplicate (4 cabins/villages)", 113: "exact duplicate of page 33", 125: "duplicate (2 lions)",
}


def prompt_for(page):
    name, action, level, rnd, desc = D[page]
    style = STYLE.format(frame=ROUND if rnd else NO_FRAME)
    if action == "KEEP":
        return REDRAW + f"Subject: {desc} {LEVEL[level]} {style}"
    return f"Pyrography tracing template. Subject: {desc} {LEVEL[level]} {style}"


def main(src, out):
    src, out = Path(src), Path(out)
    if out.exists():
        shutil.rmtree(out)
    (out / "images").mkdir(parents=True)
    lines, rows = [], []
    for n, page in enumerate(sorted(D), 1):
        name, action, level, _, _ = D[page]
        base = f"{n:02d}_page{page:03d}_{name}"
        from PIL import Image as _I
        _I.open(src / f"p{page:03d}.png").convert("RGB").save(out / "images" / f"{base}.jpg", quality=92)
        p = prompt_for(page)
        head = (f"#{n:02d}  Page {page}  {name}  [{level}]\n"
                + ("ACTION: KEEP - upload the old image as reference, then paste this prompt.\n" if action == "KEEP" else
                   f"ACTION: REPLACE ({WHY.get(page, '')}) - make a NEW image, no reference needed.\n"))
        (out / "images" / f"{base}_PROMPT.txt").write_text(head + "\n" + p + "\n")
        lines.append(head + "\n" + p + "\n")
        rows.append((n, page, name, action, level, p, out / "images" / f"{base}.jpg"))
    tip = ("IF THE RESULT IS STILL TOO DARK, reply in the same chat:\n"
           "Make it lighter: thinner lines, half as much hatching, no filled black shapes. Keep the outlines.\n")
    (out / "ALL_PROMPTS.txt").write_text(tip + "\n" + ("\n" + "-" * 70 + "\n\n").join(lines))
    build_pdf(rows, out / "PROMPT_GUIDE.pdf")
    keep = sum(r[3] == "KEEP" for r in rows)
    print(f"{len(rows)} designs: {keep} keep+redraw, {len(rows) - keep} replace")


def build_pdf(rows, path):
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
    from PIL import Image as PILImage

    pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
    pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
    h = ParagraphStyle("h", fontName="DVB", fontSize=12, leading=15)
    b = ParagraphStyle("b", fontName="DV", fontSize=8.5, leading=11)
    tag_keep = ParagraphStyle("k", fontName="DVB", fontSize=9, textColor="#1b6e2e", leading=12)
    tag_rep = ParagraphStyle("r", fontName="DVB", fontSize=9, textColor="#b3261e", leading=12)
    title = ParagraphStyle("t", fontName="DVB", fontSize=18, leading=22)

    thumbs = path.parent / ".thumbs"
    thumbs.mkdir(exist_ok=True)
    story = [Paragraph("Your book images + Nano Banana prompts", title), Spacer(1, 6),
             Paragraph("Green KEEP = upload the old image in Google Flow as reference, paste the prompt. "
                       "Red REPLACE = make a brand-new image from the prompt (old one gets bad reviews or is a duplicate). "
                       "Use portrait 3:4 and the highest resolution. If a result is still too dark, reply: "
                       "<i>Make it lighter: thinner lines, half as much hatching, no filled black shapes. Keep the outlines.</i>", b),
             Spacer(1, 10)]
    for n, page, name, action, level, p, img in rows:
        t = thumbs / f"{n:02d}.jpg"
        im = PILImage.open(img).convert("RGB")
        im.thumbnail((500, 500))
        im.save(t, quality=85)
        tag = (Paragraph("KEEP + REDRAW", tag_keep) if action == "KEEP"
               else Paragraph(f"REPLACE: {WHY.get(page, '')}", tag_rep))
        right = [Paragraph(f"#{n:02d} · Page {page} · {name} · {level}", h), tag, Spacer(1, 3), Paragraph(p, b)]
        tbl = Table([[Image(str(t), width=1.9 * inch, height=1.9 * inch * im.height / im.width), right]],
                    colWidths=[2.1 * inch, 5.3 * inch])
        tbl.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                                 ("LINEBELOW", (0, 0), (-1, -1), 0.5, "#cccccc"),
                                 ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
        story += [tbl, Spacer(1, 6)]
    SimpleDocTemplate(str(path), pagesize=letter, leftMargin=0.55 * inch, rightMargin=0.55 * inch,
                      topMargin=0.5 * inch, bottomMargin=0.5 * inch).build(story)
    shutil.rmtree(thumbs)


if __name__ == "__main__":
    main(*sys.argv[1:3])
