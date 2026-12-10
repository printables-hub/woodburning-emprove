#!/usr/bin/env python3
"""Prompts for 20 NEW book designs (replacing the 20 'coloring page' designs,
which move to the bonus) plus 30 new bonus designs. Output in batches of max 24.

Usage: python3 make_reshade_prompts.py <output_dir>
"""
import sys
from pathlib import Path

STYLE = (
    "Style: a classic black pen-and-ink wildlife illustration made as a pyrography (wood burning) tracing "
    "template, in a traditional engraving / etching style. Realistic, accurate anatomy and natural poses. "
    "The subject is shown in a small piece of its natural habitat (rocks, grass, branches, water or pine trees) "
    "arranged as a vignette that fades out softly to white paper at the edges, with no border or frame. "
    "Fine, crisp, continuous ink lines; texture and tone built only from line work: hatching and cross-hatching "
    "that follow the form, short fur and feather strokes, bark and rock texture, and light stippling. "
    "Light and airy overall: most of the page stays white and every line is clearly visible and easy to trace; "
    "darker areas are made of closer lines, never solid black fills. "
    "No grey wash, no soft airbrushed gradients, no color, no brown or sepia, no wood texture, no text, "
    "no signature. Subject large and centered, the whole vignette filling about 90% of the page. "
    "High contrast, sharp, print-ready, black ink on white, portrait 3:4."
)

LEVEL = {
    "Easy": "Simple version: clear outlines and light, open line shading with few details.",
    "Medium": "Moderate detail: clear outlines with hatching and texture strokes.",
    "Advanced": "High detail: fine hatching, cross-hatching and rich texture, still light and traceable.",
}


# ---- 20 NEW designs for the book. Each takes the place of a 'coloring page' design
# (book pattern number shown), which moves to the bonus file.
BOOK_NEW = [
    (1, "Elephant and Calf", "Medium", "an African elephant walking with her calf close beside her, dry grass and an acacia tree"),
    (2, "Tiger Portrait", "Advanced", "a front-facing tiger portrait with bold stripes drawn as shaded fur strokes and intense eyes"),
    (3, "Panda with Bamboo", "Easy", "a giant panda sitting and eating a bamboo stalk, bamboo leaves around it"),
    (4, "Penguin and Chick", "Easy", "an emperor penguin standing on the ice with a fluffy chick at its feet"),
    (5, "Polar Bear on the Ice", "Medium", "a polar bear standing on an ice floe with northern lights drawn as soft stippled ribbons in the sky"),
    (8, "Giraffe among Acacia", "Medium", "a giraffe head and long neck reaching for acacia leaves, patterned coat shaded"),
    (9, "Flamingo in the Lagoon", "Easy", "a flamingo standing on one leg in a shallow lagoon with ripples and reeds"),
    (10, "Macaw Parrot", "Medium", "a macaw parrot perched on a tropical branch with large leaves, long tail feathers"),
    (11, "Seahorse and Seaweed", "Easy", "a seahorse with a curled tail among swaying seaweed and small bubbles"),
    (13, "Floating Jellyfish", "Easy", "a jellyfish drifting with long flowing tentacles and a dome-shaped bell"),
    (15, "Tree Frog", "Easy", "a tree frog sitting on a large leaf with water droplets, big round eyes"),
    (17, "Swans in Love", "Easy", "two swans on a calm lake facing each other so their necks form a heart shape"),
    (18, "Cactus and Succulents", "Easy", "a clay pot with a cactus and several succulents of different shapes"),
    (19, "Desert Sunset", "Medium", "a desert scene with tall saguaro cacti, a mesa on the horizon and a setting sun with rays"),
    (20, "Wagon Wheel and Wildflowers", "Easy", "an old wooden wagon wheel leaning against a fence post with wildflowers growing through it"),
    (21, "Cowboy Boots and Hat", "Medium", "a pair of western cowboy boots with stitched patterns and a cowboy hat with a lasso"),
    (23, "Guitar and Roses", "Medium", "an acoustic guitar with a few roses and leaves wrapped around its neck"),
    (24, "Tea Time", "Easy", "a vintage teapot and two teacups with steam rising, a few sugar cubes and a spoon"),
    (43, "Bonsai Tree", "Medium", "a twisted bonsai tree with layered foliage pads in a shallow ceramic pot"),
    (56, "Pagoda by the Lake", "Advanced", "a Japanese pagoda on the shore of a lake with a mountain behind and cherry trees in bloom"),
]

# ---- 30 new bonus designs (not in the book, not in the first bonus list)
NEW_BONUS = [
    ("Snowy Owl in Winter", "Advanced", "a snowy owl perched on a snow-covered branch in a winter forest, white feathers shaded with soft stippling and dark flecks"),
    ("Cardinal Pair", "Medium", "a pair of cardinal birds on a snowy branch with red berries"),
    ("Red-tailed Hawk", "Medium", "a red-tailed hawk perched on a bare branch, looking sideways with sharp eyes"),
    ("Busy Beaver", "Medium", "a beaver carrying a branch beside its dam of sticks on a calm pond"),
    ("Sea Otter", "Easy", "a sea otter floating on its back holding a shell on its belly, gentle ripples around"),
    ("Bear Den", "Advanced", "a black bear mother resting at the mouth of a rocky den while two cubs play in the grass in front"),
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
    assert len(BOOK_NEW) == 20 and len(NEW_BONUS) == 30
    batches = [
        ("BATCH_1_NEW_BOOK_DESIGNS", "20 new designs for the book (each replaces a coloring-page design)",
         [(f"#N{i:02d} {t} [{lvl}]  (takes the place of book pattern {n})", f"Pen-and-ink pyrography tracing template of {d}. {LEVEL[lvl]} {STYLE}")
          for i, (n, t, lvl, d) in enumerate(BOOK_NEW, 1)]),
        ("BATCH_2_NEW_BONUS", "New bonus designs 1-24",
         [(f"#B{i:02d} {t} [{lvl}]", f"Pen-and-ink pyrography tracing template of {d}. {LEVEL[lvl]} {STYLE}")
          for i, (t, lvl, d) in enumerate(NEW_BONUS[:24], 1)]),
        ("BATCH_3_NEW_BONUS", "New bonus designs 25-30",
         [(f"#B{i:02d} {t} [{lvl}]", f"Pen-and-ink pyrography tracing template of {d}. {LEVEL[lvl]} {STYLE}")
          for i, (t, lvl, d) in enumerate(NEW_BONUS[24:], 25)]),
    ]
    md = ["# 50 new design prompts: 20 for the book + 30 for the bonus\n",
          "Settings in Flow: portrait 3:4, highest resolution (2K or 4K). No reference image needed.\n",
          "If a result is still too plain, reply: *Add more fine hatching and texture lines, keep it light and keep the edges fading to white.*\n",
          "If it is too dark, reply: *Make it lighter: less dense hatching, no filled black shapes.*\n"]
    for fname, heading, items in batches:
        (out / f"{fname}.txt").write_text("\n\n".join(f"{h}\n{p}" for h, p in items) + "\n")
        md.append(f"\n## {heading} ({len(items)})\n")
        md += [f"**{h}**\n\n```\n{p}\n```\n" for h, p in items]
    (out / "NEW_50_PROMPTS.md").write_text("\n".join(md))
    print("written to", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
