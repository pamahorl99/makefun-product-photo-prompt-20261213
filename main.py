#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example
(under 120 words, within the 1-780 character gate) to /output/entry.txt.
Every photographic decision is a labelled slot with a studio default,
so a seller swaps only the product words and pastes it into an image tool.
"""

import os
from pathlib import Path

ENTRY = (
    "Template: [FORMAT: square 1:1] studio e-commerce photo of "
    "[PRODUCT: colour + material + item], centred, filling 80% of frame, "
    "main feature facing camera, [ANGLE: three-quarter, eye-level], "
    "[LENS: 85mm, f/8, sharp front-to-back, undistorted], "
    "[BACKGROUND: seamless matte-white sweep], "
    "[LIGHTING: large softbox upper-left, fill right, subtle rim light, "
    "soft shadow beneath], [STYLE: clean premium, true colours, crisp "
    "label, no props, hands, clutter or reflections].\n"
    "Example: Square 1:1 studio e-commerce photo of a matte sage ceramic "
    "mug, centred, filling 80% of frame, handle right, three-quarter "
    "eye-level view, 85mm f/8, seamless matte-white sweep, softbox "
    "upper-left, fill and rim light, soft shadow beneath, clean premium "
    "style, true colours, no props or clutter."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, "entry outside the character gate"
    assert len(ENTRY.split()) < 120, "entry must stay under 120 words"
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
