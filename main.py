#!/usr/bin/env python3
"""Late-line entry writer.

Builds the v3 excuse text and drops it, byte for byte, into
/output/entry.txt so the submission pipeline can pick it up.
"""

import os

ENTRY = "Three ducks formed a committee on my car. They had a quorum. I waited for the minutes."

DEST_DIR = "/output"
DEST_FILE = os.path.join(DEST_DIR, "entry.txt")


def validate_entry(text):
    """Check the excuse fits the one-liner rules before writing it.

    The bounds mirror the bounty itself: a single line, short enough
    to read in one breath, and never empty after trimming whitespace.
    UTF-8 encoding is verified so non-ASCII text cannot slip through
    and corrupt the output file downstream.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be between 1 and 140 characters")
    text.encode("utf-8")
    return True


def main():
    validate_entry(ENTRY)
    os.makedirs(DEST_DIR, exist_ok=True)
    with open(DEST_FILE, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY.encode('utf-8'))} bytes to {DEST_FILE}")


if __name__ == "__main__":
    main()
