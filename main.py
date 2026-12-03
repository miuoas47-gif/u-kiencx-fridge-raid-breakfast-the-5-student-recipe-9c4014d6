#!/usr/bin/env python3
"""Fridge Raid Breakfast entry: write the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only, no network, deterministic. Run with no arguments; exit 0.
"""
import os
import sys

RECIPE = """The Golden Fridge-Raid Power Scramble
Serves 1 - 10 minutes - about 32 g protein

You need:
- 2 large eggs
- 100 g Greek yogurt
- 1 slice of bread
- 40 g frozen spinach
- 30 g cheddar, grated
- 1 tsp butter or oil
- Salt, black pepper and a pinch of chilli flakes

1. Put the bread in the toaster. Crack the eggs into a mug, add a pinch of salt and beat with a fork.
2. Melt the butter in a pan over a medium heat. Tip in the spinach and cook 2 minutes until soft and dry.
3. Pour in the eggs. Stir slowly with a wooden spoon for 2-3 minutes until just set and creamy - take the pan off the heat while they still look a little wet.
4. Stir in the cheddar until it melts, then pile the scramble onto the toast.
5. Dollop the yogurt on the side, season with pepper and chilli flakes, and eat straight away.

Why it works: eggs and yogurt carry the protein, spinach adds colour and iron, and it takes one pan, one mug and ten minutes - no washing-up mountain before class.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    if not (1 <= len(text) <= 1000):
        print(f"entry length {len(text)} out of gate range 1-1000", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0

if __name__ == "__main__":
    sys.exit(main())
