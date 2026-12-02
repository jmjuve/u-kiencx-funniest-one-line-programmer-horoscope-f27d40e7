#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes the single entry line to entry.txt (no trailing newline).
"""

import os
import sys

ENTRY = (
    "Mercury retrograde brings a rare alignment: your pull request is "
    "approved on the first review, by the senior who has never approved "
    "anything."
)

MAX_CHARS = 159


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"error: entry length {len(ENTRY)} outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if ENTRY.strip() == "":
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("error: read-back check failed", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
