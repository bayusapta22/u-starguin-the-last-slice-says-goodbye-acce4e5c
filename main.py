#!/usr/bin/env python3
"""The Last Slice Says Goodbye.

Writes the farewell speech of the last slice of pizza, in the slice's
own voice, to /output/entry.txt. Deterministic, stdlib only.
"""

import os

LINE = "I rehearsed this goodbye for three hours in the dark, and you deliver it over the sink."


def validate(line):
    """Check the entry line: 1-200 chars, a single line, not only whitespace."""
    assert isinstance(line, str), "entry line must be a string"
    assert 1 <= len(line) <= 200, f"entry line must be 1-200 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "entry line must be a single line"
    assert line.strip(), "entry line must not be only whitespace"


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
