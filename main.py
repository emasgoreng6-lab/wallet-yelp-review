#!/usr/bin/env python3
"""Write a one-line Yelp review from a tired wallet to entry.txt.

Deterministic, standard library only: no network, no randomness, no clock.
The output is a single line of at most 199 characters with no trailing
newline, written to $MAKEFUN_OUTPUT_DIR/entry.txt (default output/).
"""

import os
import stat
import sys

ENTRY = (
    "★★☆☆☆ I was promised rent money, then got emptied at 2 a.m. on a "
    "limited-edition air fryer and a gym app subscription he has opened "
    "exactly once since January."
)

MAX_CHARS = 199


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise if it breaks the contest rules."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line with no newline characters")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_CHARS}"
        )
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # A Yelp review needs its star rating up front: exactly five star glyphs.
    stars = entry.split(" ", 1)[0]
    if len(stars) != 5 or any(glyph not in "★☆" for glyph in stars):
        raise ValueError("entry must start with a five-star rating")
    return entry


def main() -> int:
    entry = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    data = entry.encode("utf-8")
    with open(output_path, "wb") as handle:
        handle.write(data)
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
