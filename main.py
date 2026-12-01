#!/usr/bin/env python3
"""One-Star Review of Planet Earth.

Writes a single-line, 1-star review of Planet Earth to /output/entry.txt.

The review: "One star. Great views, but the landlord never fixes the
potholes, the tap water tastes like a swimming pool, and my free trial of
youth expired at 30."

Angle: the planet as a badly managed rental. Three concrete, universally
recognisable complaints a reader has actually met — potholes that never get
fixed, chlorinated tap water, ageing — stacked behind one landlord, with the
"free trial of youth" as the punchline turn. Reads as a review, not a stray
joke; tight at 150 characters, one line, no wasted words.
"""

import os

ENTRY = (
    "One star. Great views, but the landlord never fixes the potholes, "
    "the tap water tastes like a swimming pool, and my free trial of "
    "youth expired at 30."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Gate: one plain-text line, 1-159 chars, not only whitespace."""
    if not 1 <= len(text) <= 159:
        raise ValueError(f"entry must be 1-159 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
