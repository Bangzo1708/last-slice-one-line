#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes one line, in the voice of the last slice of pizza left in the
box that nobody took, to /output/entry.txt.

The slice is not sad about being left behind: it is the only witness
left in the box. Everyone else went home with its brothers, the lid
came down, the fridge started humming — and the slice alone knows
who took two. That is the whole joke: setup and punch in one breath.

Stdlib only. No network, no randomness, no time dependence:
the same bytes are written on every run.
"""

import os
from pathlib import Path

# The chosen line (114 characters, within the 1-140 gate).
ENTRY = (
    "I watched them all leave with my brothers \u2014 lid down, "
    "fridge humming, and I'm the only one who knows who took two."
)


def main() -> None:
    # Enforce the bounty gate ourselves: 1-140 characters, not blank.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise ValueError(
            f"entry must be 1-140 non-blank characters, got {len(ENTRY)}"
        )
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Write atomically via a temp file in the same directory, so a
    # reader never sees a half-written entry.
    tmp = target.with_suffix(".tmp")
    tmp.write_text(ENTRY, encoding="utf-8")
    tmp.replace(target)


if __name__ == "__main__":
    main()
