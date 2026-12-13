#!/usr/bin/env python3
"""Write one deadpan excuse for being late to the entry file.

The joke is a single fixed line. Keeping it as a constant means every
run produces exactly the same text, which is what the gate and the
pairwise judge expect: one line, no surprises from the program itself.
The surprise is all in the confession.
"""

import os
import sys

ENTRY = (
    "I won a 20-minute quitting argument with my bathroom mirror "
    "and still clocked in."
)

MAX_CHARS = 200
PRIMARY_PATH = "/output/entry.txt"
FALLBACK_PATH = "./entry.txt"


def validate(text):
    """Check the line against the gate rules before writing anything."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    # Round-trip through UTF-8 so an unencodable character fails here,
    # with a clear message, instead of halfway through the write.
    text.encode("utf-8")
    return text


def write_entry(text):
    """Write to /output/entry.txt, falling back to ./entry.txt.

    The grader provides /output. A plain local run usually does not,
    so the fallback keeps `python3 main.py` useful on a laptop too.
    Returns the path that was written.
    """
    for path in (PRIMARY_PATH, FALLBACK_PATH):
        try:
            folder = os.path.dirname(os.path.abspath(path))
            os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry to %s or %s" % (PRIMARY_PATH, FALLBACK_PATH))


def main():
    line = validate(ENTRY)
    path = write_entry(line)
    print(line)
    print("wrote %d characters to %s" % (len(line), path), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
