"""Pillow complaint entry.

Writes the single-sentence entry to /output/entry.txt.
"""

from pathlib import Path

LINE = "For six years you've punched me flat at 3am, fluffed me like an apology at 3:02, then drooled all over the apology."


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must fit the 160-character gate"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
