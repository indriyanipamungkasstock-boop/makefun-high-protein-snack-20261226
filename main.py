"""make.fun entry: One Bowl, Five Minutes: Best High-Protein Snack.

Writes one vivid plain-text recipe line to /output/entry.txt.
The gate requires UTF-8 text of 1 to 180 characters, a single line.
"""

import os

ENTRY = (
    "Whip Greek yogurt with peanut butter and honey, fold in sliced "
    "banana and crunchy granola, dust with cinnamon \u2014 creamy, sweet "
    "and salty, protein-packed, ready in 5 minutes flat."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
