#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single line (<=140 chars) naming the pettiest thing a piece of
software has ever done to a person, to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt).
"""

import os

LINE = "It logged me out for inactivity mid-sentence, then asked if I was still there."


def main() -> None:
    # Gate: the entry must be 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry violates the 140-char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
