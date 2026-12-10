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
    "Style: a detailed pyrography (wood burning) PATTERN drawn in black ink on pure white paper, "
    "the way a pyrography artist draws a reference before burning. "
    "Crisp outlines with varied line weight: thicker outer contours, thinner inner lines. "
    "Show real wood-burning shading techniques in ink: stippling dots that get denser in the shadows, "
    "hatching and cross-hatching for mid-tones, short directional pull strokes that follow the form "
    "for fur, feathers, hair, petals, grass and bark, and small circular scribble texture for rough surfaces. "
    "Build a full value range from bright white highlights to deep shadow with smooth, gradual transitions, "
    "so it looks three-dimensional. Leave the highlights white. "
    "The darkest areas are made of dense lines and dots, never one flat solid black fill. "
    "No wood texture background, no brown or sepia, no color, no grey wash, no text, no signature. "
    "{frame} High contrast, sharp, print-ready, black and white only, 4K, portrait 3:4."
)
NO_FRAME = ("Remove the round wooden frame: ENLARGE the subject so it fills about 90% of the page, "
            "centered on a white background.")
ROUND = ("This is a round design: keep the round shape, remove the wooden rim, and ENLARGE it so the circle "
         "fills the full width of the page.")

LEVEL = {
    "Easy": "Beginner level: bold clear outlines and soft, simple shading in three tones (light, medium, dark).",
    "Medium": "Intermediate level: clear outlines and shading in four or five tones, with texture strokes.",
    "Advanced": "Advanced level: rich detail, fine texture strokes and a full range of tones.",
}

REDRAW = ("Redraw the picture above as a pyrography pattern. Keep the same subject, pose, composition and "
          "all of its important details. Turn every brown, glowing or solid black area into ink shading "
          "made of stippling and hatching. ")

# page: (name, level, round_design, description of the design as it is in the book)
D = {
    1: ("luna-moth", "Easy", False, "A luna moth seen from above with long trailing hind-wing tails, wing veins, eye spots and feathery antennae."),
    3: ("mushroom-trio", "Medium", False, "Three toadstool mushrooms of different heights on a mossy patch with grass, gills under the caps and dots on the caps. Sky behind them stays white."),
    5: ("cabin-under-the-stars", "Medium", False, "A small cabin among pine trees on a hill under a starry sky with a crescent moon. Show the night sky with light stippling and white outlined stars, not black."),
    7: ("moon-witch", "Medium", False, "A young woman in a wide-brimmed witch hat with long flowing wavy hair, stars and a crescent moon around her. Calm, friendly face."),
    9: ("swirl-butterfly", "Easy", False, "A butterfly with open wings decorated with flowing swirls, with small dots and swirls around it."),
    11: ("lotus-knot-mandala", "Medium", True, "A symmetrical mandala of lotus petals and interlaced knot work."),
    13: ("loyal-dog", "Medium", False, "A front-facing portrait of a friendly short-haired dog with soft eyes and ornate details around it."),
    15: ("dragon-face", "Advanced", False, "A front-facing horned dragon face with spiky crest and scales, powerful but not scary."),
    17: ("sunburst-butterfly", "Medium", False, "A butterfly with detailed wing patterns in front of a fan of sunburst rays and small stars."),
    21: ("witch-hat", "Easy", False, "A pointed witch hat decorated with stars and swirls, with sparkles and stars around it."),
    23: ("sailing-ship", "Advanced", False, "A three-masted tall ship with full sails on rolling waves, with rigging lines."),
    25: ("enchanted-forest-path", "Advanced", False, "A path through an arch of tall trees with twisting roots and branches, light glowing at the far end (the glow is left white)."),
    27: ("all-seeing-eye", "Medium", False, "A large detailed eye with eyelashes in an ornamental surround with stars and moon phases."),
    29: ("forest-spirit", "Advanced", False, "A wise old tree spirit face with a long beard of roots and leafy branches as hair, gentle expression."),
    31: ("mermaid", "Medium", False, "A mermaid swimming with flowing hair, scaled tail and fins, surrounded by curling wave swirls."),
    33: ("dragonfly", "Medium", False, "A dragonfly seen from above with four open veined wings and a segmented body, small stars around it."),
    35: ("crocodile-eye", "Advanced", False, "A close-up side view of a crocodile head with its eye, bumpy scales and ridges."),
    37: ("witch-with-starry-hat", "Medium", False, "A witch with a pointed starry hat and long flowing hair, stars around her. Calm, friendly look."),
    39: ("fox-face", "Medium", False, "A front-facing fox face with large pointed ears, fluffy cheek fur and bright eyes."),
    41: ("sun-goddess", "Medium", False, "A woman seen from behind with long hair falling down her back, in front of a sunburst, with flowers at the bottom. Keep it modest: hair and flowers cover her."),
    43: ("little-witch", "Easy", False, "A cute little girl witch with a big pointed hat, a dress, a crescent moon and leafy vines around her."),
    45: ("sun-and-moon", "Medium", True, "A crescent moon inside a round sun mandala of rays and patterns."),
    47: ("celestial-ibex", "Medium", False, "A leaping ibex/goat with curved horns, decorative swirls and stars around it."),
    49: ("sunburst-tulip", "Easy", False, "A single tulip with two leaves in front of a fan of sunburst rays."),
    51: ("bee", "Easy", False, "A honeybee seen from above with open veined wings and a striped fuzzy body, small dots around it."),
    53: ("witch-hat-and-broom", "Easy", False, "A pointed witch hat lying with a broom, with stars around."),
    55: ("owl-with-halo", "Medium", False, "A front-facing owl with spread wings, large round eyes, layered feathers and a halo behind the head."),
    57: ("potion-bottles", "Medium", False, "A group of old glass bottles and jars of different shapes with corks and labels without text."),
    59: ("lotus-face", "Medium", False, "A serene face with closed eyes in the center of a large open lotus flower."),
    61: ("moon-bear", "Medium", False, "A front-facing bear or wolf head with a small crescent moon on its forehead and thick fur."),
    63: ("sun-face", "Easy", True, "A smiling sun face with spiky pointed rays around it."),
    65: ("mirror-frame", "Easy", True, "An ornate decorative frame of scrolls and leaves around an EMPTY white center (for writing a name)."),
    67: ("hooded-swordsman", "Medium", False, "A hooded figure holding a sword with smoke-like swirls around."),
    69: ("star-mandala", "Medium", True, "A symmetrical star-shaped mandala with layered petals and geometric patterns."),
    71: ("eagle-portrait", "Medium", False, "A front-facing eagle head and chest with layered feathers and a sharp hooked beak."),
    73: ("forest-ghost", "Medium", False, "A mysterious cloaked figure standing among tall misty trees; the mist is left white with light stippling."),
    75: ("octopus", "Medium", False, "An octopus with curling tentacles spread out, suckers on the tentacles."),
    77: ("chain-knot", "Easy", True, "Interlocking chain links woven in a circle."),
    79: ("dagger-and-star", "Easy", True, "A dagger crossing a four-pointed star inside a ring."),
    81: ("star-cat", "Medium", False, "A front-facing cat portrait with big eyes, whiskers and small stars around the head."),
    83: ("sunflower-sun-face", "Medium", True, "A calm sun face in the center of layered sunflower petals."),
    85: ("mirror-frame-2", "Medium", True, "An ornate round frame of flowers and scrolls around an EMPTY white center."),
    87: ("winged-unicorn", "Medium", False, "A winged unicorn rearing up with flowing mane and tail and feathered wings."),
    89: ("moonlit-village", "Advanced", False, "A village of cottages on rolling hills under a crescent moon. Night sky in light stippling, not black."),
    91: ("dragon", "Advanced", False, "A dragon head and coiling neck in side view with horns and overlapping scales."),
    93: ("moon-and-stars-mandala", "Advanced", True, "A crescent moon and stars inside a detailed round mandala border."),
    95: ("butterfly-in-bloom", "Advanced", False, "A butterfly resting among many flowers and leaves."),
    97: ("forest-cabin", "Advanced", False, "A cabin in the woods with a path, trees around it and light glowing from the windows (glow left white)."),
    99: ("tulip-2", "Medium", False, "A tulip with leaves in front of a decorative ornamental background."),
    101: ("dragon-eye", "Advanced", False, "A close-up dragon eye surrounded by swirling scales."),
    103: ("masked-hood", "Medium", False, "A hooded figure with a cloth mask over the lower face, flowing fabric folds."),
    105: ("tree-of-life", "Advanced", True, "A tree of life with spreading branches and roots inside a circle."),
    107: ("owl-2", "Advanced", False, "A front-facing owl with wings spread wide and detailed feathers."),
    109: ("starry-night-village", "Advanced", False, "A village with trees under a starry night sky. Sky in light stippling with white stars."),
    111: ("leaping-stag", "Medium", False, "A stag leaping with antlers and legs stretched, decorative swirls around it."),
    113: ("dragonfly-2", "Medium", False, "A dragonfly with glowing veined wings and a segmented body (draw it in a different pose from the first dragonfly: side view, resting on a reed)."),
    115: ("tabby-cat", "Medium", False, "A front-facing tabby cat portrait with striped fur and big eyes."),
    117: ("moonlit-tree", "Medium", False, "A bare tree in a landscape under a full moon. Sky in light stippling, not black."),
    119: ("bear-silhouette", "Easy", False, "A front-facing bear head in bold tribal style."),
    121: ("butterfly-with-flowers", "Easy", False, "A butterfly with open wings and small flowers on each side."),
    123: ("tribal-butterfly", "Easy", False, "A butterfly with curling decorative wing tips."),
    125: ("roaring-lion", "Advanced", False, "A roaring lion head with a wild flowing mane."),
    127: ("lion", "Advanced", False, "A calm front-facing lion with a big flowing mane of curling locks."),
    129: ("eagle-head", "Easy", False, "A front-facing eagle head with small flowers on top."),
    131: ("tribal-dragon", "Easy", False, "A coiled dragon in tribal style."),
}

def prompt_for(page):
    name, level, rnd, desc = D[page]
    style = STYLE.format(frame=ROUND if rnd else NO_FRAME)
    return REDRAW + f"Subject: {desc} {LEVEL[level]} {style}"


def main(src, out):
    src, out = Path(src), Path(out)
    if out.exists():
        shutil.rmtree(out)
    (out / "images").mkdir(parents=True)
    lines, rows = [], []
    for n, page in enumerate(sorted(D), 1):
        name, level, _, _ = D[page]
        action = "KEEP"
        base = f"{n:02d}_page{page:03d}_{name}"
        from PIL import Image as _I
        _I.open(src / f"p{page:03d}.png").convert("RGB").save(out / "images" / f"{base}.jpg", quality=92)
        p = prompt_for(page)
        head = (f"#{n:02d}  Page {page}  {name}  [{level}]\n"
                + "ACTION: upload the old image, then paste this prompt.\n")
        (out / "images" / f"{base}_PROMPT.txt").write_text(head + "\n" + p + "\n")
        lines.append(head + "\n" + p + "\n")
        rows.append((n, page, name, action, level, p, out / "images" / f"{base}.jpg"))
    tip = ("IF THE RESULT IS STILL TOO DARK, reply in the same chat:\n"
           "Make it lighter: thinner lines, less dense hatching, no filled black shapes. Keep the shading made of dots and lines.\n")
    (out / "ALL_PROMPTS.txt").write_text(tip + "\n" + ("\n" + "-" * 70 + "\n\n").join(lines))
    build_pdf(rows, out / "PROMPT_GUIDE.pdf")
    print(f"{len(rows)} designs, all redrawn")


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
             Paragraph("Upload the old image in Google Flow, paste its prompt. "
                       "Use portrait 3:4 and the highest resolution. If a result is still too dark, reply: "
                       "<i>Make it lighter: thinner lines, less dense hatching, no filled black shapes. Keep the shading made of dots and lines.</i>", b),
             Spacer(1, 10)]
    for n, page, name, action, level, p, img in rows:
        t = thumbs / f"{n:02d}.jpg"
        im = PILImage.open(img).convert("RGB")
        im.thumbnail((500, 500))
        im.save(t, quality=85)
        tag = Paragraph("REDRAW AS SHADED PYROGRAPHY PATTERN", tag_keep)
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
