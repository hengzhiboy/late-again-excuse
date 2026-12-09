#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one funny, believable excuse for arriving late to
/output/entry.txt. The excuse is a single sentence under 140
characters, as the competition gate requires.
"""

import os

EXCUSE = (
    "I was on time until a goose claimed the pavement and, "
    "frankly, I wasn't going to argue with a goose."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"

# Why this line: a goose blocking the pavement is a small, specific,
# everyday obstacle with a real menace behind it, so the excuse is
# surprising on first read and still holds up at second glance --
# nobody argues with a goose. No stock traffic, alarm or bus line.
def main() -> None:
    text = EXCUSE.strip()
    assert text, "excuse must not be empty"
    assert "\n" not in text, "excuse must be a single line"
    assert len(text) <= MAX_CHARS, f"excuse is {len(text)} chars, over 140"
    terminators = sum(text.count(c) for c in ".!?")
    assert terminators == 1, "excuse must be a single sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
