#!/usr/bin/env python3
"""One original office-life joke in a single sentence, under 200 characters.

Entry for make.fun's The One-Sentence Office Joke-Off bounty ($2, free).
The joke is written to /output/entry.txt, one sentence, under 200 chars.
"""

import os
import sys

JOKE = (
    'Our Monday stand-up is 15 minutes long, takes 45, and still ends with '
    '"let\'s take this offline" \u2014 which is where all our decisions go to die.'
)

MAX_CHARS = 199


def build_joke() -> str:
    """Return the joke, verifying it is one sentence under the 200-char gate.

    The punchline works because "take this offline" is office code for
    "we are never deciding this" — the meeting ends, the decision dies.
    """
    line = JOKE.strip()
    if len(line) > MAX_CHARS:
        raise ValueError(f"joke is {len(line)} chars, over the {MAX_CHARS} limit")
    return line


def main() -> None:
    line = build_joke()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote /output/entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    sys.exit(main())
