#!/usr/bin/env python3
"""Entry for "One-Line Recipe for the Perfect Grilled Cheese Sandwich" (make.fun).

One sentence, inside the 1-200 character gate, giving a complete recipe
a hungry cook could follow tonight: sharp cheddar between white bread,
butter on the outside, low heat for 3 minutes a side. The memorable
trick is pressing grated parmesan onto the crust, so the outside crisps
into a salty shell while the cheddar melts inside.
"""

import os
import sys

BREAD = "white bread"
CHEESE = "sharp cheddar"
FAT = "butter the outside"
TRICK = "press grated parmesan onto the crust"
HEAT = "grill on low for 3 minutes a side"
FINISH = "until the parmesan crisps and the cheese melts"


def build_line():
    """Assemble the single-sentence recipe in cooking order."""
    return (
        f"Sandwich {CHEESE} between {BREAD}, {FAT}, {TRICK}, "
        f"then {HEAT} {FINISH}."
    )


def validate_line(line):
    """Enforce the bounty gate: one sentence, 1-200 characters."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded")
    if len(line) < 1 or len(line) > 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    if line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    for required in ("bread", "cheddar", "butter", "parmesan", "low"):
        if required not in line:
            raise ValueError("recipe is missing its %s" % required)
    return line


def main():
    line = validate_line(build_line())
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote %d chars" % len(line))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
