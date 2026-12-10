"""Data for every pattern in the book.

Key = the 8-character id at the end of the image file name from Flow
(e.g. Luna_moth_pyrography_template_aa9f493e.jpg -> "aa9f493e").

Each entry: (title, level, kind, pro_tip)
  level: Easy / Medium / Advanced
  kind:  picks the step-by-step instructions (see KINDS below)
"""

PATTERNS = {
    # ---------------- EASY ----------------
    "aa9f493e": ("Luna Moth", "Easy", "wings",
                 "Keep the long tails smooth: burn each one in a single slow stroke, turning the board instead of your wrist."),
    "5ea5ccad": ("Simple Butterfly", "Easy", "wings",
                 "A perfect first project. Burn only the outlines on day one, then come back and add soft shading near the body."),
    "75314e80": ("Dragonfly", "Easy", "wings",
                 "Leave most of the wings as bare wood. A few light veins and a darker body make the wings look see-through."),
    "b03a3998": ("Little Hedgehog", "Easy", "fur",
                 "Burn the spines as quick flicks from the body outward. Lift the pen while still moving so each spine ends in a sharp point."),
    "3a373537": ("Rabbit in Wildflowers", "Easy", "fur",
                 "Keep the rabbit light and fluffy: use short, soft strokes and leave the chest and tail almost unburned."),
    "d82a41a6": ("Horse Head", "Easy", "fur",
                 "Burn the mane with long flowing strokes that follow the curve of the neck. Vary the pressure so some hair strands are darker."),
    "6353674d": ("Hummingbird and Trumpet Flowers", "Easy", "feathers",
                 "Shade the throat with tiny overlapping scales. Keep the wing tips very light to show fast movement."),
    "2690b217": ("White-tailed Deer", "Easy", "fur",
                 "Burn the antlers first while your hand is fresh. Shade just one side of each tine to make them look round."),
    "c69e11d9": ("Classic Rose", "Easy", "flower",
                 "Start shading at the center of the rose, where the petals are deepest, and work outward to lighter petals."),
    "6386a97c": ("Sunflower", "Easy", "flower",
                 "Fill the seed head with small circles (scumbling): tighter and darker near the edge, looser in the middle."),
    "9892638d": ("Tulip with Sunrays", "Easy", "flower",
                 "Use a ruler or a strip of card as a guide for the sunrays so every line is straight and even."),
    "ac8b9bed": ("Sea Turtle", "Easy", "scales",
                 "Shade each shell plate darker at its edges and leave the middle light. The shell will look domed."),
    "e96ccc9e": ("Wolf on the Rock", "Easy", "fur",
                 "Burn the rock with rough crosshatching and the wolf with soft pull strokes; the contrast makes the wolf stand out."),
    "1fcaeda8": ("Toadstool Mushrooms", "Easy", "nature",
                 "Leave the spots on the caps as bare wood and shade around them. That is easier than burning the spots."),
    "b9c4ac84": ("Sunburst Butterfly", "Easy", "wings",
                 "Burn the butterfly first, then the rays. Stop the rays a little before they touch the wings so the butterfly stays clear."),
    "d9f5a6ca": ("Tribal Butterfly", "Easy", "wings",
                 "Bold shapes like these look best with smooth, even shading. Use a shading tip at low heat and fill slowly in small circles."),
    "3152be88": ("Tribal Dragon", "Easy", "scales",
                 "Burn the outline at an even speed so the line weight never changes. Then fill the shapes with smooth, flat shading."),
    "8a4b42d0": ("Lotus Knot Mandala", "Easy", "mandala",
                 "Mark the center with a pencil dot and burn one section, then turn the board and repeat. Every section will match."),
    "1d2a057f": ("Butterfly with Blossoms", "Easy", "wings",
                 "Keep the flowers lighter than the butterfly so it is clearly the main subject."),
    "3a90b1c0": ("Winged Unicorn", "Easy", "fur",
                 "Burn the feathers of the wings in rows, darkest where each row tucks under the one above."),

    # ---------------- MEDIUM ----------------
    "a7c2c4e1": ("Loyal Dog", "Medium", "fur",
                 "Look at a photo of your own dog. Adding one small detail, like a collar tag with a name, turns this into a gift."),
    "5abb9349": ("Fox Face", "Medium", "fur",
                 "The white cheek fur and chest should stay almost bare. Darken only the area right around them to make them glow."),
    "3b43ab01": ("Cat with Stars", "Medium", "fur",
                 "Leave a tiny unburned dot in each eye as the light reflection. It brings the cat to life."),
    "82717b4a": ("Bear Portrait", "Medium", "fur",
                 "Bear fur is thick: use longer, overlapping pull strokes and build the dark areas in three or four light layers."),
    "f86c21f2": ("Moon Bear", "Medium", "fur",
                 "Burn the crescent moon on the forehead very lightly so it reads as a mark, not a hole."),
    "d02ed807": ("Eagle with Flowers", "Medium", "feathers",
                 "Shade the flowers gently and save your darkest tones for the eagle's eye and beak edge."),
    "81ca6074": ("Eagle Portrait", "Medium", "feathers",
                 "Each feather is darkest at its base, where it tucks under the next one. Work in rows from the beak toward the chest."),
    "3b9b4b80": ("Owl in Flight", "Medium", "feathers",
                 "Burn the long wing feathers with one steady stroke each. Short, broken strokes look messy on large feathers."),
    "2fc9c24e": ("Owl with Halo", "Medium", "feathers",
                 "Keep the halo light and even. A ring of fine stippling looks softer than a dark solid line."),
    "e5dae120": ("Honeybee", "Medium", "wings",
                 "Use small circles (scumbling) for the fuzzy body and very thin light lines for the wing veins."),
    "a1036ca0": ("Starry Dragonfly", "Medium", "wings",
                 "Leave the small stars as bare wood and stipple the background around them. Do not burn the stars."),
    "493958de": ("Mermaid", "Medium", "scales",
                 "Burn the hair in long S-shaped strokes. Shade the tail scales one row at a time, darker at each scale's lower edge."),
    "9b8ce79e": ("Octopus", "Medium", "scales",
                 "Shade under each tentacle where it curls, and leave the suckers as light circles with a dark edge on one side."),
    "5a15a3d6": ("Sun and Moon Mandala", "Medium", "mandala",
                 "Burn the moon slightly lighter than the sun pattern around it, so the moon becomes the center of attention."),
    "14839fc9": ("Star Mandala", "Medium", "mandala",
                 "Use the same heat setting for every repeat. Write the setting down in your notes so you can come back to it."),
    "15582970": ("Chain Knot", "Medium", "object",
                 "Each link goes over and under the next. Darken the link that goes underneath right where it disappears."),
    "ed40b9b2": ("Dagger and Star", "Medium", "object",
                 "Leave a thin bright line along the blade unburned. That reflection makes it look like metal."),
    "0d511ec7": ("Lotus Face", "Medium", "figure",
                 "Keep the face very light with only soft shading. Put more detail and darkness into the petals around it."),
    "4eab0edc": ("Ornate Name Frame", "Medium", "frame",
                 "The open center is made for a name, a date or a family initial. Pencil the letters first, then burn them with the writing tip."),
    "198420ca": ("Round Frame", "Medium", "frame",
                 "Burn a short quote, a wedding date or a pet's name in the center. Center the text by folding a paper copy in half."),
    "a7426923": ("Hooded Swordsman", "Medium", "figure",
                 "Burn the smoke swirls with very light heat and quick strokes so they look soft and moving."),
    "cfe78d65": ("Hat and Broom", "Medium", "object",
                 "Burn the broom bristles as long fast strokes from the binding outward, darkest close to the binding."),
    "9876608e": ("Leaping Ibex", "Medium", "fur",
                 "Keep the stars around the ibex light. A dark animal on a light background shows the movement best."),
    "d2b16b58": ("Sunflower Sun Face", "Medium", "flower",
                 "Shade each petal darker at its base, where it meets the face, and lighter at the tip."),
    "5ff64a7c": ("Smiling Sun", "Medium", "flower",
                 "Shade the rays from the face outward, and keep the face itself lighter so the smile stays easy to read."),
    "50c7c7c1": ("Moonlit Tree", "Medium", "scene",
                 "Leave the full moon as bare wood. A soft ring of stippling around it makes it glow."),
    "fef879c6": ("Tall Ship", "Medium", "scene",
                 "Burn the sails very lightly with soft shading on one side. Save the dark tones for the hull and the waves under it."),
    "ef999a47": ("Tree Spirit", "Medium", "figure",
                 "Use long bark-like strokes for the beard and darker shading in the deep cracks to make the face look carved."),
    "104cd291": ("Tulip Medallion", "Medium", "flower",
                 "Burn the round border first, then the tulip. Turning the board as you go keeps the circle smooth."),

    # ---------------- ADVANCED ----------------
    "9b80fd97": ("Roaring Lion", "Advanced", "fur",
                 "Shade the open mouth in layers. Leave the teeth as bare wood with a thin dark outline for the strongest contrast."),
    "64d7d37c": ("Majestic Lion", "Advanced", "fur",
                 "The mane is made of many curls. Burn each curl darker on the inside of the curve and let it fade toward the tip."),
    "2cb6b186": ("Tabby Cat with Sunburst", "Advanced", "fur",
                 "Burn the tabby stripes with pull strokes in the direction of the fur, never as flat filled shapes."),
    "fe38832c": ("Coiled Dragon", "Advanced", "scales",
                 "Work the scales in rows along the body. Each scale gets a dark edge on the side facing away from the light."),
    "2e0a30c6": ("Dragon Eye", "Advanced", "scales",
                 "Start with the pupil and the eye, then build the scales outward. Keep a bright, unburned highlight on the eyeball."),
    "511f123d": ("Butterfly in Bloom", "Advanced", "flower",
                 "Lots of overlapping flowers: shade where one petal goes under another. That is what creates depth."),
    "e9e58f37": ("Moon and Stars Mandala", "Advanced", "mandala",
                 "Burn all the outlines first at one heat setting, then do the shading ring by ring from the center outward."),
    "2fb5fd27": ("Tree of Life", "Advanced", "nature",
                 "Branches and roots mirror each other. Burn one branch, then its matching root, so both sides stay balanced."),
    "06883a5b": ("Old Bottles", "Advanced", "object",
                 "Glass is all about highlights: leave long bright stripes unburned on each bottle and darken the edges."),
    "05a79c53": ("Forest Path", "Advanced", "scene",
                 "Trees in the distance should be lighter and less detailed than the ones in front. This creates the feeling of depth."),
    "94c23c63": ("Cabin in the Woods", "Advanced", "scene",
                 "Leave the windows bare and stipple softly around them. The cabin will look like it has warm light inside."),
    "d10bf0aa": ("Snowy Cabin", "Medium", "scene",
                 "Snow is bare wood. Shade only the shadows on the snow, under the trees and the cabin roof, with light stippling."),
    "69508c4b": ("Moonlit Village", "Advanced", "scene",
                 "Burn the sky with light, even stippling and leave the moon and stars bare. Keep the houses' walls lighter than their roofs."),
    "003d8f90": ("Village under the Stars", "Advanced", "scene",
                 "The swirling sky takes patience: burn the swirls with long curved strokes, all going in the same direction."),
    "ae932cf6": ("Forest Phantom", "Advanced", "figure",
                 "The figure's robe is darkest at the center and fades into the trees. Build it up slowly with many light layers."),
    "fea850e1": ("Masked Wanderer", "Advanced", "figure",
                 "Fabric folds: burn dark in the deep part of each fold and leave the raised part light. Follow the fold with long strokes."),
}

LEVELS = ["Easy", "Medium", "Advanced"]

LEVEL_INFO = {
    "Easy": {"time": "1 to 2 hours", "size": "6 to 8 in (15 to 20 cm)", "dots": 1,
             "intro": "Clear outlines and simple shading. Start here, even if you have burned before: these "
                      "patterns are the best way to learn how your pen behaves."},
    "Medium": {"time": "2 to 4 hours", "size": "8 to 10 in (20 to 25 cm)", "dots": 2,
               "intro": "More texture and more tones. You will use pull strokes, hatching and stippling together "
                        "on one piece."},
    "Advanced": {"time": "4 to 8 hours or more", "size": "10 to 12 in (25 to 30 cm)", "dots": 3,
                 "intro": "Rich detail and a full range of tones from white to deep brown. Take your time and "
                          "burn over several sessions."},
}

KINDS = {
    "fur": {
        "nibs": "Writing (ball) tip, shading tip, small skew/knife tip",
        "tech": "Pull strokes, layering, soft shading",
        "steps": [
            "Transfer the outline, the eyes, the nose and a few lines showing which way the fur grows.",
            "Burn the eyes and nose first with the writing tip at medium heat. Leave a small bare-wood dot in each eye as a highlight.",
            "Burn the fur with short pull strokes in the direction it grows. Start in the darkest areas (around the eyes, under the chin, inside the ears) and flick outward.",
            "Make shadows darker by adding more layers of strokes, not by turning up the heat.",
            "Finish with one light pass of the shading tip over the shadow side to blend everything together.",
        ],
    },
    "feathers": {
        "nibs": "Writing (ball) tip, skew/knife tip, shading tip",
        "tech": "Feather rows, fine lines, layered shading",
        "steps": [
            "Transfer the outline, the eye, the beak and the edges of the main feather groups.",
            "Burn the eye and beak first. Keep a bare-wood highlight in the eye.",
            "Work one row of feathers at a time. Each feather is darkest at its base, where it tucks under the next feather.",
            "Add fine barb lines with the skew tip, angled out from the center of each large feather.",
            "Deepen the shadows where the wings meet the body and under the head with a few extra layers.",
        ],
    },
    "wings": {
        "nibs": "Writing (ball) tip, shading tip",
        "tech": "Outlines, fine veins, stippling",
        "steps": [
            "Transfer the body, the wing edges and the main veins.",
            "Burn the outlines with a steady medium line. Burn the veins thinner and lighter.",
            "Burn the same part on both wings one after the other (turn the board), so both sides match.",
            "Fill the wing patterns with stippling or soft shading. Leave large areas bare for contrast.",
            "Burn the body last, with small circles or short strokes for a fuzzy texture.",
        ],
    },
    "flower": {
        "nibs": "Writing (ball) tip, shading tip",
        "tech": "Petal shading, gradients, line work",
        "steps": [
            "Transfer the outlines of the petals, the leaves and the stem.",
            "Burn all the outlines with a light, even line.",
            "Shade each petal darkest at its base and where it tucks under another petal, fading toward the edge.",
            "Leave a thin bare rim along curled petal edges. It makes them look like they catch the light.",
            "Add the leaf veins last with quick, light strokes from the center line outward.",
        ],
    },
    "mandala": {
        "nibs": "Writing (ball) tip, shading tip",
        "tech": "Even line work, stippling, repeated shading",
        "steps": [
            "Transfer carefully. Mark the center point and check that the circles are round.",
            "Burn all the outlines first at one heat setting, so every line has the same weight.",
            "Work from the center outward and turn the board for each section. Keep your hand in the same comfortable position.",
            "Shade the repeats one ring at a time, so every repeat in a ring looks the same.",
            "Use stippling for background areas and keep the darkest tones for the deepest gaps only.",
        ],
    },
    "scales": {
        "nibs": "Writing (ball) tip, shading tip",
        "tech": "Scale shading, outlines, gradients",
        "steps": [
            "Transfer the outline and the main rows of scales or plates.",
            "Burn the outlines with a medium line.",
            "Shade each scale or plate darker on one edge and lighter in the middle. Use the same side every time.",
            "Work along the body in rows, so the light always comes from the same direction.",
            "Darken the areas where the body turns away or goes under something.",
        ],
    },
    "scene": {
        "nibs": "Writing (ball) tip, shading tip, skew/knife tip",
        "tech": "Depth, stippling, hatching, bark texture",
        "steps": [
            "Transfer the main shapes: buildings, trees, the horizon and the path or water.",
            "Burn the objects closest to you first, with the strongest lines and the most detail.",
            "Burn things in the distance lighter and with less detail. This is what makes a scene look deep.",
            "Burn the sky with light stippling and leave the moon, stars and lit windows as bare wood.",
            "Use vertical pull strokes for tree bark and horizontal lines with small gaps for water.",
        ],
    },
    "figure": {
        "nibs": "Writing (ball) tip, shading tip",
        "tech": "Fabric folds, soft shading, hatching",
        "steps": [
            "Transfer the outline of the figure, the face and the main folds.",
            "Burn the face very lightly. A face looks best with few lines and soft shading.",
            "Burn the folds with long strokes that follow the fabric: dark in the deep part of each fold, light on the raised part.",
            "Build the darkest areas slowly with several light layers.",
            "Finish the background last, keeping it lighter than the figure.",
        ],
    },
    "object": {
        "nibs": "Writing (ball) tip, shading tip, skew/knife tip",
        "tech": "Highlights, crosshatching, texture",
        "steps": [
            "Transfer the outlines and mark where the highlights go with a light pencil X (you will leave them bare).",
            "Burn the outlines with a medium line.",
            "Shade each object from its darkest side toward the highlight.",
            "Use crosshatching for the deepest shadows and leave the highlights as bare wood.",
            "Add small texture details (grain, bristles, cracks) last.",
        ],
    },
    "nature": {
        "nibs": "Writing (ball) tip, shading tip",
        "tech": "Texture strokes, stippling, shading",
        "steps": [
            "Transfer the main shapes.",
            "Burn the outlines with a light, even line.",
            "Shade the undersides and the areas facing away from the light.",
            "Add texture: bark lines, moss dots and grass flicks.",
            "Check the balance from a distance and darken only where it needs more depth.",
        ],
    },
    "frame": {
        "nibs": "Writing (ball) tip, shading tip, calligraphy tip (optional)",
        "tech": "Ornament line work, stippling, lettering",
        "steps": [
            "Transfer the frame. Pencil your name, date or quote in the center and check the spacing.",
            "Burn the frame outlines first, turning the board as you go.",
            "Shade the frame: darker where scrolls turn under, light on the raised parts.",
            "Burn the lettering last with the writing tip at medium heat, slowly and evenly.",
            "Erase the pencil lines once the wood has cooled.",
        ],
    },
}

# Designs moved out of the printed book (131-page limit) into the digital bonus pack.
BONUS_FROM_BOOK = [
    "ae932cf6", "fea850e1", "06883a5b", "2e0a30c6",            # advanced
    "a7426923", "cfe78d65", "ed40b9b2", "15582970", "5ff64a7c",
    "198420ca", "f86c21f2", "a1036ca0", "104cd291",            # medium
    "3152be88", "d9f5a6ca",                                    # easy
]

# All 65 designs, in the order of the original book (old page number -> design id).
# Where a design was replaced in Flow, the new design takes the old page's place.
ORIGINAL_ORDER = [
    ("aa9f493e", 1), ("1fcaeda8", 3), ("d10bf0aa", 5), ("6353674d", 7), ("5ea5ccad", 9),
    ("8a4b42d0", 11), ("a7c2c4e1", 13), ("2690b217", 15), ("b9c4ac84", 17), ("ac8b9bed", 21),
    ("fef879c6", 23), ("05a79c53", 25), ("d82a41a6", 27), ("ef999a47", 29), ("493958de", 31),
    ("a1036ca0", 33), ("3a373537", 35), ("b03a3998", 37), ("5abb9349", 39), ("c69e11d9", 41),
    ("6386a97c", 43), ("5a15a3d6", 45), ("e96ccc9e", 47), ("9892638d", 49), ("e5dae120", 51),
    ("cfe78d65", 53), ("2fc9c24e", 55), ("06883a5b", 57), ("0d511ec7", 59), ("f86c21f2", 61),
    ("5ff64a7c", 63), ("198420ca", 65), ("a7426923", 67), ("14839fc9", 69), ("81ca6074", 71),
    ("ae932cf6", 73), ("9b8ce79e", 75), ("15582970", 77), ("ed40b9b2", 79), ("3b43ab01", 81),
    ("d2b16b58", 83), ("4eab0edc", 85), ("3a90b1c0", 87), ("69508c4b", 89), ("fe38832c", 91),
    ("e9e58f37", 93), ("511f123d", 95), ("94c23c63", 97), ("104cd291", 99), ("2e0a30c6", 101),
    ("fea850e1", 103), ("2fb5fd27", 105), ("3b9b4b80", 107), ("003d8f90", 109), ("9876608e", 111),
    ("75314e80", 113), ("2cb6b186", 115), ("50c7c7c1", 117), ("82717b4a", 119), ("1d2a057f", 121),
    ("d9f5a6ca", 123), ("9b80fd97", 125), ("64d7d37c", 127), ("d02ed807", 129), ("3152be88", 131),
]
