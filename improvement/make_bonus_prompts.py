#!/usr/bin/env python3
"""Write the 50 bonus-design prompts (same style as the book) in batches of 24.

Usage: python3 make_bonus_prompts.py <output_dir>
"""
import sys
from pathlib import Path

STYLE = (
    "Style: a STYLIZED decorative pyrography pattern, a bold black ink design made for wood burning, like a "
    "tattoo flash or linocut illustration. NOT a realistic drawing, NOT a photo-realistic engraving, NOT a "
    "coloring page. Strong, clean, confident black outlines define every shape. Inside the shapes the shading "
    "is graphic and decorative: rows of parallel hatching lines, short pull strokes set in patterns, and small "
    "stipple dots, with plenty of clear white areas between them. Simplified, stylized forms with ornamental "
    "details such as curls, scallops, swirls and petal or feather patterns; a slightly symmetrical, balanced design. "
    "The subject stands on its own on a pure white background with only a small decorative accent around it "
    "(a few leaves, swirls, stars, dots or a simple ground line). No realistic background scenery, no forest, "
    "jungle, clouds or landscape filling the page. If the subject is a scene or landscape, stylize it and contain "
    "it inside a simple circle or arch shape with a clean edge. "
    "No soft gradients, no realistic 3D volume, no photographic lighting, no grey wash. "
    "No solid black areas bigger than a small spot, no wood texture, no brown or sepia, no color, no text, "
    "no signature, no frame. The subject is large and centered, filling about 85% of the page. "
    "High contrast, sharp, print-ready, black and white only, portrait 3:4."
)

LEVEL = {
    "Easy": "Beginner level: bold simple shapes, few details, light decorative hatching.",
    "Medium": "Intermediate level: more ornamental detail and hatching patterns, still lots of white space.",
    "Advanced": "Advanced level: rich ornamental detail and dense hatching patterns, every area still clear and readable.",
}

# (title, level, subject)
BONUS = [
    # ---- batch 1: wildlife & pets
    ("Barn Owl on a Fence Post", "Medium", "a barn owl with a heart-shaped face perched on an old wooden fence post, a few wildflowers at the base"),
    ("Grizzly Catching Salmon", "Advanced", "a grizzly bear standing in a waterfall catching a leaping salmon, splashing water and rocks"),
    ("Bull Moose in the Marsh", "Medium", "a bull moose with wide antlers standing in a marsh among tall reeds, pine trees behind"),
    ("Sleeping Fox", "Easy", "a red fox curled up asleep with its bushy tail wrapped over its nose, a few fallen leaves around"),
    ("Eagle over the Lake", "Advanced", "a bald eagle in flight with wings spread wide over a calm mountain lake with pine trees"),
    ("Mountain Goat", "Medium", "a mountain goat with a shaggy coat standing on a rocky cliff edge, distant peaks behind"),
    ("Curious Raccoon", "Medium", "a raccoon peeking out of a hollow log, with ferns and mushrooms around the log"),
    ("Chickadee on a Pine Branch", "Easy", "a small chickadee bird perched on a pine branch with two pinecones"),
    ("Mallards in the Cattails", "Medium", "a pair of mallard ducks swimming among cattails with gentle ripples on the water"),
    ("Golden Retriever Puppy", "Easy", "a happy golden retriever puppy sitting with a ball between its paws"),
    ("German Shepherd Portrait", "Medium", "a front-facing German shepherd head portrait with alert ears and a calm, loyal expression"),
    ("Kitten in a Yarn Basket", "Easy", "a sleeping kitten curled up in a woven basket with balls of yarn"),
    ("Galloping Mustangs", "Advanced", "three wild mustang horses galloping side by side with flowing manes, dust at their hooves"),
    ("Prairie Bison", "Medium", "a bison standing on the open prairie, side view, thick shaggy fur on the head and shoulders"),
    ("Winter Wolf", "Advanced", "a front-facing gray wolf head portrait with snowflakes caught in its thick fur, piercing calm eyes"),
    ("Twin Fawns", "Medium", "two spotted whitetail fawns lying together in tall grass and wildflowers"),
    ("Great Blue Heron", "Medium", "a great blue heron standing in shallow water among reeds, with its reflection below"),
    ("Bear Cub in a Tree", "Easy", "a cute black bear cub hugging and climbing a tree trunk, a few leaves around"),
    ("Bugling Elk", "Advanced", "a bull elk bugling with its head raised in a mountain meadow, misty peaks behind"),
    ("Barred Owl Close-up", "Medium", "a close-up front-facing barred owl face with dark round eyes and striped feather pattern"),
    ("Chipmunk with Acorns", "Easy", "a chipmunk sitting on a tree stump holding an acorn, oak leaves around"),
    ("Proud Peacock", "Advanced", "a peacock with its tail feathers fully spread in a fan, each eye-spot feather detailed"),
    ("Farm Rooster", "Medium", "a rooster crowing on top of a wooden farm fence, long curved tail feathers"),
    ("Monarchs on Milkweed", "Easy", "two monarch butterflies resting on blooming milkweed flowers"),
    # ---- batch 2: scenes, flowers, sea, seasonal & gifts
    ("Lighthouse on the Rocks", "Medium", "a tall striped lighthouse on a rocky coast with waves crashing below and a few seagulls"),
    ("Red Barn and Windmill", "Medium", "a rustic barn with a windmill beside it, a wooden fence and rows of crops in front"),
    ("Covered Bridge", "Medium", "an old covered wooden bridge over a stream, trees with autumn leaves on both banks"),
    ("Mountain Sunrise", "Medium", "a mountain range at sunrise with sunrays, a pine forest in the foreground and a winding river"),
    ("Forest Waterfall", "Advanced", "a waterfall flowing over mossy rocks into a pool, surrounded by ferns and tall trees"),
    ("Truck with a Christmas Tree", "Medium", "a vintage pickup truck carrying a Christmas tree in the back, snow on the ground"),
    ("Peonies in a Mason Jar", "Medium", "a bouquet of full peony flowers in a mason jar"),
    ("Wildflower Meadow", "Easy", "a cluster of daisies, poppies and cornflowers growing together with grass"),
    ("Lavender Bundle", "Easy", "a bundle of lavender sprigs tied with twine in a bow"),
    ("Magnolia Branch", "Easy", "a magnolia branch with two open blossoms and a bud"),
    ("Hibiscus Flower", "Easy", "a large open hibiscus flower with its long stamen and two leaves"),
    ("Breaching Whale", "Medium", "a humpback whale breaching out of the ocean with water splashing around it"),
    ("Seashells and Starfish", "Easy", "an arrangement of seashells, a scallop shell, a conch and a starfish on a little sand"),
    ("Leaping Dolphins", "Medium", "two dolphins leaping out of curling ocean waves"),
    ("Anchor and Compass", "Easy", "a ship's anchor wrapped with rope in front of a nautical compass rose"),
    ("Koi Circle", "Medium", "two koi fish swimming in a circle around each other among lotus pads and ripples"),
    ("Christmas Ornament Trio", "Easy", "three round Christmas ornament designs side by side: a reindeer, a snowflake and a sprig of holly"),
    ("Snowman in the Pines", "Easy", "a friendly snowman with a scarf and top hat between small snowy pine trees"),
    ("Pumpkin Patch", "Easy", "a group of pumpkins of different sizes with curly vines and autumn leaves"),
    ("Family Tree", "Medium", "a tree with heart-shaped leaves and roots, with an EMPTY ribbon banner across the trunk and small EMPTY oval tags on the branches for writing family names"),
    ("Sunflower Welcome Wreath", "Easy", "a round wreath of sunflowers and leaves with an EMPTY white center for writing a family name or 'Welcome'"),
    ("Boho Arrows and Feathers", "Easy", "two crossed arrows with three hanging feathers and small beads"),
    ("Compass Rose Mandala", "Medium", "a detailed compass rose with ornate points inside a round mandala border"),
    ("Coffee Time", "Easy", "a steaming coffee mug with coffee beans scattered in front"),
    # ---- batch 3
    ("Fishing Day", "Medium", "a trout jumping out of a stream toward a fishing fly, with a fishing rod and reel crossing the scene"),
    ("Hot Air Balloons", "Medium", "three hot air balloons floating over a valley with rolling hills and a small village"),
]


def prompt(title, level, subject):
    return f"Stylized pyrography pattern of {subject}. {LEVEL[level]} {STYLE}"


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    assert len(BONUS) == 50, len(BONUS)
    batches = [BONUS[0:24], BONUS[24:48], BONUS[48:]]
    md = ["# 50 bonus designs: Nano Banana prompts\n",
          "Same shaded pyrography style as the book. Paste each prompt as it is (no reference image needed). "
          "Settings: portrait 3:4, highest resolution (2K or 4K).\n",
          "If one comes out too dark, reply: *Make it lighter: less dense hatching, no filled black shapes. "
          "Keep the shading made of dots and lines.*\n"]
    n = 0
    for b, items in enumerate(batches, 1):
        lines, md_rows = [], [f"\n## Batch {b} ({len(items)} designs)\n"]
        for title, level, subject in items:
            n += 1
            p = prompt(title, level, subject)
            lines.append(f"#{n:02d} {title} [{level}]\n{p}\n")
            md_rows.append(f"**#{n:02d} {title}** · {level}\n\n```\n{p}\n```\n")
        (out / f"BONUS_BATCH_{b}.txt").write_text("\n".join(lines))
        md += md_rows
    (out / "BONUS_50_PROMPTS.md").write_text("\n".join(md))
    print(f"{n} prompts in {len(batches)} batches -> {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
