#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Builds the entry line from its parts (sign, omen, payoff) and writes it
to out/entry.txt inside MAKEFUN_OUTPUT_DIR (or ./out as fallback).
"""

import os
import sys


def build_horoscope():
    sign = "Mercury retrograde"
    omen = "brings a rare alignment"
    payoff = (
        "your pull request is approved on the first review, "
        "by the senior who has never approved anything."
    )
    line = f"{sign} {omen}: {payoff}"
    # Normalise any accidental double spaces so the line stays exactly
    # one clean sentence.
    return " ".join(line.split())


def write_entry(text):
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    line = build_horoscope()
    if len(line) > 159:
        print(f"entry too long: {len(line)} chars", file=sys.stderr)
        return 1
    path = write_entry(line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
