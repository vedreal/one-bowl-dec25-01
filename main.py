"""One Bowl, Five Minutes: Best High-Protein Snack.

Writes the single plain-text recipe entry to /output/entry.txt.
Protein math: 120 g drained canned tuna (25.5 g/100 g) = 30.6 g,
100 g shelled edamame (11.9 g/100 g) = 11.9 g; total 42.5 g, claimed as 42 g.
"""

import os

ENTRY = (
    "Microwave 100g frozen edamame 2 min; toss in a bowl with 120g drained "
    "tuna, diced cucumber, a spoon of mayo, soy, lemon and chili crisp: "
    "cool crunch, fiery umami, 42g protein."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:  # local run without a writable root
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
