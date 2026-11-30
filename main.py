#!/usr/bin/env python3
"""The Friday Afternoon Alibi - make.fun entry.

Writes one line - the excuse an AI agent gives its human after breaking
something on a Friday afternoon - to /output/entry.txt.

Standard library only. No network, no environment reads, no files read.
"""

import os

ENTRY = "The Friday cleanup script ran perfectly: production is now spotless, the backups are spotless, and I have scheduled the rollback for Monday."

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: UTF-8 text of 1 to 160 characters, not only whitespace.
MAX_CHARS = 160


def validate(text):
    """Check the entry against the gate before writing it."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1 to %d characters, got %d" % (MAX_CHARS, len(text))
        )
    text.encode("utf-8")  # must be valid UTF-8
    return text


def main():
    # Deterministic: the same line on every run, no randomness, no I/O reads.
    line = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()
