#!/usr/bin/env python3
"""Viral AI One-Line Jokes: write one original one-line joke to /output/entry.txt.

The joke is written by hand in this file (no network, no randomness, no
external input): a single line, well under 280 characters.
"""
import os

JOKE = (
    "My AI apologized for its mistake, then made the exact same "
    "mistake again \u2014 confidently, and this time in bullet points."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = JOKE.strip()
    assert "\n" not in text, "joke must be a single line"
    assert 1 <= len(text) <= 280, "joke must be 1-280 characters"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
