"""The Cat's One-Line Resignation Letter.

Writes the entry line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output), deterministically.
The brief caps the line at 25 words.
"""

import os

LINE = (
    "Dear human, I resign: 6 a.m. yowling was overtime, the "
    "litter box was never in my contract, and the sunny spot "
    "is coming with me."
)


def main() -> None:
    assert len(LINE.split()) <= 25, "entry line exceeds the 25-word cap"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
