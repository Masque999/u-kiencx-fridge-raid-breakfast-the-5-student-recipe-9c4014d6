#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete 10-minute, high-protein student breakfast recipe
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure stdlib, no network, no input files: the recipe is a constant
below, so every run produces byte-identical output.
"""

import os
import sys

ENTRY = """Golden Pan Raid - Chilli-Honey Eggs on Yogurt Toast
Serves 1 - 10 minutes - one pan - about 40 g protein

Ingredients
- 2 eggs
- 2 slices bread
- 150 g Greek yogurt
- 30 g cheddar, grated
- 80 g frozen spinach
- 1 tsp chilli flakes
- 1 tsp honey
- 1 tsp butter or oil
- Salt and pepper

Steps
1. Toast the bread and spread it with half the yogurt.
2. Melt the butter in a pan over medium heat, add the spinach and cook 3 minutes until wilted and dry.
3. Beat the eggs with salt, pepper and half the chilli, then pour over the spinach.
4. Stir gently until just set, then fold in the cheddar until melted.
5. Pile the eggs onto the toast and spoon over the rest of the yogurt.
6. Drizzle with honey, scatter the remaining chilli and eat at once.

Protein per serving: about 40 g (eggs 12 g, yogurt 15 g, cheddar 7 g, bread 6 g).
"""


def main() -> int:
    text = ENTRY.strip() + "\n"
    if not (1 <= len(text) <= 1000):
        print(f"entry is {len(text)} chars, must be 1-1000", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
