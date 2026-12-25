#!/usr/bin/env python3
"""The Beige Intern: one one-line excuse for being late to work.

Writes exactly one line (1-140 characters) to /output/entry.txt.
The joke is built like the excuses that win these contests: a concrete
time, a petty workplace grievance, and a final detail that reframes the
delay as a negotiation the speaker lost.
"""

import os

EXCUSE = (
    "Sorry I'm late: at 8:47 the printer held my badge hostage until I "
    "apologized for calling it 'the beige intern' in front of the new hires."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def check(text: str) -> str:
    """Return the excuse unchanged if it obeys the contest gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text or not text.strip():
        raise ValueError("excuse must be one non-empty line")
    return text


def main() -> None:
    line = check(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"{len(line)} characters")


if __name__ == "__main__":
    main()
