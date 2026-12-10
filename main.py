#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke generator.

The program's whole job is to produce a single funny line about the
moment a phone dies at 1% battery, and write it to /output/entry.txt.
The line is fixed and hand-written: a joke earns its laugh from one
tight, lived-in image, not from a random draw, so there is no
randomness here, no network, and nothing read from outside this repo.
Standard library only.
"""

import os

JOKE = (
    "My phone died at 1% halfway through 'I love you' \u2014 "
    "my mum got 'I love y' and now thinks I died hating vowels."
)


def main() -> None:
    line = JOKE.strip()
    if not line or len(line) > 140:
        raise SystemExit("joke line must be 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
