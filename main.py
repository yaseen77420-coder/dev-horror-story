#!/usr/bin/env python3
"""Entry for "The One-Sentence Dev Horror Story".

Writes exactly one horror story for developers in a single sentence
(at most 200 characters) to /output/entry.txt.
Standard library only, no network, reads nothing.
"""

import os

MAX_CHARS = 200  # the sealed scorer's limit for this bounty

LINE = "I ran rm -rf in the wrong folder and watched ten years of code turn into a bedtime story I tell new hires."

assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
assert 1 <= len(LINE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
