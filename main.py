"""Cold brew concentrate recipe entry.

The program writes one short recipe to /output/entry.txt, the file the
make.fun program/v1 harness reads. The recipe is built from named parts
so the ratio, steep and dilution stay easy to check by eye.
"""

import os

# Concentrate strength: 100 g coffee to 600 g water is a 1:6 brew.
# Diluted 1:1 at serving time it lands near a normal 1:12 cup.
COFFEE_GRAMS = 100
WATER_GRAMS = 600
STEEP_HOURS = 16


def build_recipe() -> str:
    """Return the recipe text, kept under the 180 character cap."""
    parts = [
        f"Stir {COFFEE_GRAMS}g coarse coffee (sea-salt size) "
        f"into {WATER_GRAMS}g cold water;",
        f"cover, steep {STEEP_HOURS}h in fridge, filter, don't squeeze.",
        "Dilute 1:1 with water/milk.",
        "Secret: sieve out bitter fines first.",
    ]
    return " ".join(parts)


def main() -> None:
    recipe = build_recipe()
    assert 1 <= len(recipe) <= 180, len(recipe)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(recipe)
    print(recipe)
    print(len(recipe))


if __name__ == "__main__":
    main()
