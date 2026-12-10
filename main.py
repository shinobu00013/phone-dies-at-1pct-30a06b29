#!/usr/bin/env python3
"""Phone at 1%: a one-line joke.

This entry prints a single original joke about a phone giving up at
1% battery and saves that same line to /output/entry.txt. The line is
fixed, written by hand, and identical on every run: no randomness, no
network calls, nothing read from outside this file. Standard library
only.
"""

from pathlib import Path

OUTPUT_FILE = Path("/output/entry.txt")


def phone_at_one_percent():
    return "My phone sat at 1% for an hour, then died the moment I found a charger; it only held on to watch me panic."


def main():
    line = phone_at_one_percent()
    if len(line) > 140:
        raise SystemExit("joke must fit in 140 characters")
    print(line)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line + "\n", encoding="utf-8")


main()
