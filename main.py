#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one bathroom-mirror note to /output/entry.txt: the mirror
itself speaking, dry and fond, to whoever just woke up and found
their hair lost its fight with the pillow. Stdlib only, no network,
no input, deterministic.
"""

import os

LINE = (
    "Your hair lost its fight with the pillow again. "
    "Brush your teeth \u2014 today is still winnable."
)


def main() -> None:
    # One line: no embedded newline, 1-140 UTF-8 characters.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry violates the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
