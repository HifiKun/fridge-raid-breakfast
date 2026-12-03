"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete 10-minute, high-protein breakfast recipe — a catchy
name, ingredients with amounts, numbered steps and protein per serving —
to /output/entry.txt (1-1000 characters, UTF-8).
"""

import os

RECIPE = """Sunrise Scramble: The 10-Minute Fridge-Raid Power Plate

Serves 1 · 10 minutes · 1 pan + 1 bowl

Ingredients
- 2 eggs
- 150 g Greek yogurt
- 40 g oats
- 1 slice bread
- 100 g frozen mixed veg
- 1 tsp oil or butter
- Salt, black pepper, chilli flakes

Steps
1. Heat the oil in a pan over medium heat. Tip in the frozen veg and cook 2 minutes until hot and sizzling.
2. Beat the eggs with a pinch of salt and pepper. Pour over the veg and stir gently for 2 minutes until just set and creamy.
3. Toast the bread. Spoon the yogurt into a bowl, stir in the oats and leave 1 minute to soften.
4. Pile the scramble onto the toast, season with pepper and chilli flakes — a splash of soy sauce or hot sauce too if you have it — and eat with the yogurt-oats on the side.

Protein: about 35 g per serving."""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
