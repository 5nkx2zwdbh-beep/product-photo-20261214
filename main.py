#!/usr/bin/env python3
"""Product photo prompt formula, under 120 words total.

Fill-in template with every photographic decision locked as
a slot, plus one filled example. Standard library only.
Revised after gate check: under 120 words with example.
"""

import os
from pathlib import Path

LINE = (
    "Template: 'Studio product photo of [PRODUCT] on [SURFACE], "
    "[BACKGROUND], [LIGHTING], shot at [ANGLE] with [LENS], "
    "[STYLE], sharp label, soft shadow, no hands, no text.' "
    "Example: 'Studio product photo of a matte ceramic mug on "
    "warm oak, cream seamless backdrop, diffused window light "
    "from left, 45-degree angle, 85mm lens, minimal editorial "
    "style, sharp label, soft shadow, no hands, no text.'"
)
MAX_WORDS = 120
ANCHORS = ("[product]", "[lighting]", "[lens]", "example:")


def validate(line):
    """Gate: single line, word cap held, slots and example kept."""
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be a single trimmed line")
    words = line.split()
    if len(words) >= MAX_WORDS:
        raise ValueError(f"{len(words)} words not under the {MAX_WORDS} gate")
    lowered = line.lower()
    missing = [word for word in ANCHORS if word not in lowered]
    if missing:
        raise ValueError(f"anchors missing: {missing}")
    if "ceramic mug" not in lowered:
        raise ValueError("the filled example went missing")
    # Every photographic decision is a slot in the template
    # and a concrete choice in the mug example: surface,
    # background, angle, lens and style all locked twice.
    for slot in ("[surface]", "[background]", "[angle]", "[style]"):
        assert slot in lowered, f"slot {slot} unlocked"
    assert "85mm" in lowered and "45-degree" in lowered
    assert len(words) < 120, "the cap is the contest rule"
    return line


def main():
    line = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"formula locked, {len(line.split())} words, studio ready")


if __name__ == "__main__":
    main()
