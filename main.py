#!/usr/bin/env python3
"""Write the competition artifact: one line to your boss you'd never send.

The line lives in entry.txt beside this file; LINE below is the canonical copy
so the program stands alone if entry.txt is missing. Either way the output is
the same bytes on every run: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

LINE = (
    'You forwarded me my own deck asking "thoughts?" — my thought is '
    "the copy you presented at the all-hands still says Author: me."
)

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def load_line() -> str:
    """Prefer the authored file; fall back to the embedded copy."""
    try:
        with open(SOURCE, encoding="utf-8") as handle:
            return handle.read().strip()
    except OSError:
        return LINE


def main() -> int:
    line = load_line()
    if not line or len(line) > 200:  # the gate: 1 to 200 UTF-8 characters
        print("the line must hold 1 to 200 characters", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")

    print(f"wrote {len(line)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
