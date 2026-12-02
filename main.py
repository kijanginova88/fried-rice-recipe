#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). The recipe gives exact amounts for
the sauce, the protein, the vegetables, the egg and the aromatics;
step-by-step cooking with times and heat levels; two variation ideas;
and three tips for grains that stay separate, smoky and never soggy.
The gate allows 1 to 1000 characters; this text is 849 characters.
"""

import os

RECIPE = """FRIED RICE, SERIOUSLY UPGRADED

For 2: 400 g cold day-old rice, 2 eggs, 150 g chicken thigh, 100 g mixed veg (peas, carrot, corn), 3 spring onions, 3 garlic cloves, 1 tbsp ginger.
SAUCE: 2 tbsp soy, 1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp sugar, pinch of white pepper.
Heat wok on high 2 min until smoking. Oil, fry chicken 3 min, set aside. Scramble eggs 1 min, set aside. Fry garlic and ginger 30 sec, add veg 2 min. Add rice, press flat, fry 3 min undisturbed, then toss. Pour sauce around the edges so it sizzles, toss 2 min. Return chicken and egg, toss 1 min. Finish with spring onions.
VARIATIONS: Swap chicken for prawns and add chilli. Or go vegetarian with tofu and mushrooms.
TIPS: 1) Cold rice only - warm rice steams and clumps. 2) Wok smoking hot for wok hei. 3) Sauce around the edges, never on the rice, so grains stay separate."""


def main() -> None:
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
