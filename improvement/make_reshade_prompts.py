#!/usr/bin/env python3
"""Prompts to replace the 20 'coloring page' designs (same subject, fully shaded)
plus 30 new bonus designs. Output in batches of max 24.

Usage: python3 make_reshade_prompts.py <output_dir>
"""
import sys
from pathlib import Path

STYLE = (
    "Style: a FULLY SHADED pyrography (wood burning) drawing in black ink on pure white paper, like a finished "
    "pyrography artwork reference. This must NOT look like a coloring page: no empty outline shapes. "
    "Every part of the subject has tone and texture: stippling dots that get denser in the shadows, hatching and "
    "cross-hatching for mid-tones, short directional pull strokes that follow the form for fur, feathers, hair, "
    "petals, grass and bark, and small circular scribble texture for rough surfaces. "
    "Strong light from the upper left: bright white highlights, soft mid-tones and deep shadows with smooth, "
    "gradual transitions, so the subject looks three-dimensional and realistic. "
    "Include a shaded setting around the subject (ground, grass, foliage, water or a stippled sky) that fades to "
    "white at the edges. Varied line weight, crisp details. "
    "The darkest areas are made of dense lines and dots, never one flat solid black fill. "
    "No wood texture background, no brown or sepia, no color, no grey wash, no frame, no text, no signature. "
    "The subject is large and centered, filling about 90% of the page. "
    "High contrast, sharp, print-ready, black and white only, 4K, portrait 3:4."
)

LEVEL = {
    "Easy": "Beginner level: clear shapes and simple shading in three tones (light, medium, dark).",
    "Medium": "Intermediate level: shading in four or five tones, with texture strokes.",
    "Advanced": "Advanced level: rich detail, fine texture strokes and a full range of tones.",
}

REF = ("If an image is attached, keep its subject, pose and composition, but redraw it fully shaded. ")

# ---- 20 book designs that look like coloring pages: same subject, fully shaded
RESHADE = [
    (1, "Luna Moth", "Easy", "a luna moth seen from above with long trailing tails, soft gradient shading on the wings from body to edges, eye spots, fuzzy shaded body and feathery antennae, resting on two leaves"),
    (2, "Toadstool Mushrooms", "Easy", "three toadstool mushrooms of different heights on a mossy mound with grass and small ferns, rounded caps shaded dark at the edges with white spots left bare, shaded gills underneath"),
    (3, "Snowy Cabin", "Medium", "a small log cabin with glowing windows among snowy pine trees, smoke curling from the chimney, a night sky in soft stippling with white stars and a crescent moon, blue-grey shadows on the snow drawn with light stippling"),
    (4, "Hummingbird and Trumpet Flowers", "Medium", "a hummingbird hovering and sipping from trumpet flowers, iridescent throat shown with tiny overlapping scales, shaded wings with motion, leaves and vines with dark shadows between them"),
    (5, "Simple Butterfly", "Easy", "a butterfly with open wings decorated with flowing swirl patterns, wings shaded darker near the body and lighter at the edges, resting on a flower head"),
    (8, "White-tailed Deer", "Advanced", "a white-tailed deer buck with full antlers standing in a forest clearing, realistic shaded fur with pull strokes, light chest, shaded ferns and trees behind"),
    (9, "Sunburst Butterfly", "Easy", "a butterfly with patterned wings in front of a fan of sunrays, the wings richly shaded with stippling, the rays drawn as fine lines fading outward"),
    (10, "Sea Turtle", "Medium", "a sea turtle swimming over coral and seaweed, shell plates shaded darker at the edges, wrinkled shaded skin, light rays coming through the water and small bubbles"),
    (11, "Tall Ship", "Advanced", "a three-masted tall ship with billowing shaded sails on rolling waves, detailed rigging, darker hull, waves with foam and shaded troughs, a few seagulls and soft clouds"),
    (13, "Horse Head", "Medium", "a horse head in side view with a long flowing shaded mane, realistic shading on the muzzle, cheek and neck muscles, a bright eye highlight"),
    (15, "Mermaid", "Medium", "a mermaid swimming upward with long flowing shaded hair, a scaled tail with each scale shaded, fins with fine lines, swirling waves and bubbles around her"),
    (17, "Rabbit in Wildflowers", "Easy", "a rabbit sitting among wildflowers and grass, soft fluffy fur shaded with short pull strokes, darker ears and back, light chest, shaded grass at the base"),
    (18, "Little Hedgehog", "Easy", "a hedgehog walking among autumn leaves with a small mushroom, spines drawn as dense shaded strokes, soft shaded face and belly, cast shadow on the ground"),
    (19, "Fox Face", "Medium", "a front-facing red fox face with large ears, realistic fur shading with pull strokes, white cheeks and chest left light, dark ear insides and soft shading around the eyes"),
    (20, "Classic Rose", "Easy", "a single open rose with stem, leaves and a few thorns, each petal shaded darker at its base and where it tucks under another, leaves with shaded veins"),
    (21, "Sunflower", "Easy", "a large sunflower with petals shaded from base to tip, a seed head filled with circular scumbling texture darker at the edge, two shaded leaves"),
    (23, "Wolf on the Rock", "Medium", "a wolf sitting on a rocky outcrop under a full moon, thick shaded fur with pull strokes, shaded rock texture with crosshatching, pine trees and a stippled night sky"),
    (24, "Tulip with Sunrays", "Easy", "a single tulip with two leaves in front of fine sunrays, petals shaded with soft gradients and fine vein lines, leaves shaded darker toward the stem"),
    (43, "Winged Unicorn", "Medium", "a winged unicorn rearing up with flowing shaded mane and tail, feathered wings shaded row by row, muscular body with soft shading, small stars and clouds around"),
    (56, "Dragonfly", "Easy", "a dragonfly resting on a reed, four veined wings with light stippled tone, a shaded segmented body, the reed and water ripples below"),
]

# ---- 30 new bonus designs (not in the book, not in the first bonus list)
NEW_BONUS = [
    ("Snowy Owl in Winter", "Advanced", "a snowy owl perched on a snow-covered branch in a winter forest, white feathers shaded with soft stippling and dark flecks"),
    ("Cardinal Pair", "Medium", "a pair of cardinal birds on a snowy branch with red berries"),
    ("Red-tailed Hawk", "Medium", "a red-tailed hawk perched on a bare branch, looking sideways with sharp eyes"),
    ("Busy Beaver", "Medium", "a beaver carrying a branch beside its dam of sticks on a calm pond"),
    ("Sea Otter", "Easy", "a sea otter floating on its back holding a shell on its belly, gentle ripples around"),
    ("Mother Bear and Cubs", "Advanced", "a mother bear walking along a riverbank with two cubs following her, pine trees behind"),
    ("Pheasant in the Grass", "Medium", "a ring-necked pheasant walking through tall autumn grass"),
    ("Wild Turkey", "Medium", "a wild turkey strutting with its tail fully fanned"),
    ("Lynx Portrait", "Advanced", "a front-facing lynx portrait with long ear tufts and a thick ruff, snowflakes falling"),
    ("Bighorn Ram", "Medium", "a bighorn ram head in three-quarter view with heavy curled horns"),
    ("Loon on the Lake", "Medium", "a loon with its chick swimming on a calm lake with reflections and distant pines"),
    ("Jumping Bass", "Medium", "a largemouth bass leaping out of the water toward a fishing lure, splash and lily pads"),
    ("Labrador with Decoy", "Medium", "a Labrador retriever sitting proudly next to a wooden duck decoy"),
    ("Highland Cow", "Medium", "a front-facing Highland cow portrait with long shaggy bangs and wide horns"),
    ("Cat in the Window", "Easy", "a cat sitting on a windowsill looking out, with potted plants and curtains"),
    ("Draft Horses", "Advanced", "two draft horses in harness pulling a plow through a field, a farmhouse in the distance"),
    ("Old Grist Mill", "Advanced", "an old stone grist mill with a large wooden water wheel beside a flowing creek"),
    ("Lakeside Dock", "Medium", "a wooden dock on a lake with two Adirondack chairs and a lantern, mountains across the water"),
    ("Country Church", "Medium", "a small white country church with a steeple among trees and a picket fence"),
    ("Steam Train on a Trestle", "Advanced", "an old steam locomotive with smoke crossing a wooden trestle bridge over a valley"),
    ("Vintage Motorcycle", "Medium", "a vintage motorcycle in side view with chrome details and leather seat"),
    ("Sailboat at Sunset", "Easy", "a small sailboat on a calm lake with a setting sun and its reflection"),
    ("Campfire Under the Stars", "Medium", "a tent and a crackling campfire by a lake under a starry sky with pine trees"),
    ("Gnome Home", "Easy", "a tiny gnome house built in a tree stump with a round door, window and mushrooms around it"),
    ("Bee Skep and Honeycomb", "Easy", "an old woven bee skep with bees flying around and a piece of honeycomb in front"),
    ("Autumn Leaf Wreath", "Easy", "a round wreath of maple and oak leaves with acorns and an EMPTY center for writing a name"),
    ("Dandelion in the Wind", "Easy", "a dandelion seed head with seeds blowing away in the wind"),
    ("Bearded Iris", "Easy", "two bearded iris flowers with long leaves"),
    ("Cherry Blossom and Bird", "Easy", "a cherry blossom branch with a small bird perched among the flowers"),
    ("Teddy Bear", "Easy", "a cuddly teddy bear sitting with a heart-shaped balloon, for a baby gift"),
]


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    assert len(RESHADE) == 20 and len(NEW_BONUS) == 30
    batches = [
        ("BATCH_1_REPLACE_BOOK_DESIGNS", "Replace the 20 coloring-page designs in the book (same subject, fully shaded)",
         [(f"#{n:02d} {t} [{lvl}]  (book pattern {n})", REF + f"Pyrography drawing of {d}. {LEVEL[lvl]} {STYLE}")
          for n, t, lvl, d in RESHADE]),
        ("BATCH_2_NEW_BONUS", "New bonus designs 1-24",
         [(f"#B{i:02d} {t} [{lvl}]", f"Pyrography drawing of {d}. {LEVEL[lvl]} {STYLE}")
          for i, (t, lvl, d) in enumerate(NEW_BONUS[:24], 1)]),
        ("BATCH_3_NEW_BONUS", "New bonus designs 25-30",
         [(f"#B{i:02d} {t} [{lvl}]", f"Pyrography drawing of {d}. {LEVEL[lvl]} {STYLE}")
          for i, (t, lvl, d) in enumerate(NEW_BONUS[24:], 25)]),
    ]
    md = ["# 50 prompts: fix the coloring-page designs + new bonus designs\n",
          "Settings in Flow: portrait 3:4, highest resolution (2K or 4K). "
          "For batch 1 you can also upload the current book image as a reference: the prompt keeps its "
          "composition and adds the shading.\n",
          "If a result is still too plain, reply: *Add much more shading: stippling and hatching on every part, "
          "deeper shadows, keep the highlights white.*\n",
          "If it is too dark, reply: *Make it lighter: less dense hatching, no filled black shapes.*\n"]
    for fname, heading, items in batches:
        (out / f"{fname}.txt").write_text("\n\n".join(f"{h}\n{p}" for h, p in items) + "\n")
        md.append(f"\n## {heading} ({len(items)})\n")
        md += [f"**{h}**\n\n```\n{p}\n```\n" for h, p in items]
    (out / "RESHADE_AND_BONUS_50_PROMPTS.md").write_text("\n".join(md))
    print("written to", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
