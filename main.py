#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse — make.fun entry.

Candidates considered (gate: 1-280 characters):
- hard-coded /Users/me/final_FINAL2 path + uncommitted .env files
- "everywhere" includes the file I forgot to commit
Chosen: the README literally stops there because the local machine
holds three uncommitted advantages; elsewhere the code is a stranger.
"""

import os
import sys

LINE = (
    "The README stops at 'works on my machine' because that's the only "
    "place with the uncommitted file, yesterday's database, and my "
    "cached login — everywhere else, the code has to introduce itself."
)


def main() -> None:
    text = LINE + "\n"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate 1-280"
    assert text.strip() and "\n" not in LINE, "entry must be one non-empty line"
    if len(sys.argv) > 1:
        out = sys.argv[1]
    elif os.path.isdir("/output"):
        out = "/output/entry.txt"
    else:
        out = "./entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
