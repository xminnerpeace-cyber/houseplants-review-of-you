"""Houseplant's one-line review, written to /output/entry.txt.

One line, one rating, one very tired plant.
"""

from pathlib import Path

LINE = "★★★☆☆ — Rotates me weekly for the 'aesthetic,' reads my crispy brown tips as new growth, and calls me dramatic whenever I drop a leaf in protest."


def write_entry() -> Path:
    target = Path("/output") / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = write_entry()
    print(written.read_text(encoding="utf-8"))
