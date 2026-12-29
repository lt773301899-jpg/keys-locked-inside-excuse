#!/usr/bin/env python3
"""The keys locked themselves in — one sentence, to /output/entry.txt (162 characters)."""
import os

ENTRY = (
    "We didn't lock ourselves inside on purpose — the door was open, "
    "the hallway looked cosy, and frankly we've been carrying you for "
    "years without a single thank-you."
)

LIMIT = 200
OUT = "/output/entry.txt"


def _valid(text):
    return 1 <= len(text) <= LIMIT


def main():
    if not _valid(ENTRY):
        raise SystemExit("entry length out of gate")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
