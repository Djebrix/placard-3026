"""Placard from 3026: a single museum wall card for a 2026 household object.

Writes one deadpan, single-sentence wall card to /output/entry.txt.
Deterministic: the text is a constant, so every run writes identical bytes.
Python standard library only.
"""

from pathlib import Path

PLACARD = (
    "Television remote control, 2026: a palm-sized plastic wand of "
    "forty-odd buttons, most of them never pressed, operated from the sofa "
    "to summon moving pictures and routinely lost between the cushions "
    "until the sofa itself was moved."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(PLACARD, encoding="utf-8")


if __name__ == "__main__":
    main()
