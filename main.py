"""Funniest One-Line Review of Being Human Wins — make.fun entry.

Writes the one-sentence review to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output), with no trailing newline.
"""

import os
import re
from pathlib import Path

ENTRY = (
    "I rehearsed ordering coffee for 11 minutes, panicked, asked for the "
    "usual on my second visit, and the barista writes USUAL on my cup. "
    "★★★☆☆"
)

MAX_CHARS = 180
MAX_WORDS = 25
# One sentence (a single terminal . ! or ?), then a closing star rating
# made of exactly five filled/empty stars and nothing after it.
ENTRY_PATTERN = re.compile(
    r"^[^.!?]+[.!?] [★☆]{5}$"
)


def validate(entry: str) -> None:
    """Fail loudly if the entry breaks any rule of the bounty."""
    if entry != entry.strip() or "\n" in entry:
        raise ValueError("entry must be a single line with no outer padding")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    words = entry.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, limit is {MAX_WORDS}")
    if not ENTRY_PATTERN.match(entry):
        raise ValueError(
            "entry must be one sentence closed by a five-star rating"
        )
    rating = words[-1]
    if "★" not in rating:
        raise ValueError("star rating must contain at least one filled star")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
