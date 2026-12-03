#!/usr/bin/env python3
"""The Last Slice Says Goodbye.

Writes the farewell speech of the last slice of pizza, in the slice's
own voice, to /output/entry.txt. Deterministic, stdlib only.
"""

import os

LINE = "I rehearsed this goodbye for three hours in the dark, and you deliver it over the sink."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
