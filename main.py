#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes.

One line, written in the voice of a software changelog: a fix that
finally shipped for the planet. The entry is assembled from parts
below so every piece is written out in the open.
"""
import os

PART_1 = "Fixed: brain freeze now caps at a "
PART_2 = "3-second warning sting instead of "
PART_3 = "a full cranial reboot."

ENTRY = PART_1 + PART_2 + PART_3

# The angle: brain freeze is a real, mildly annoying thing everyone
# knows from eating ice cream too fast. The patch recasts it as a
# shipped software fix: the pain is capped, the reboot is gone.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"({len(ENTRY)} characters)")
    print(ENTRY)


if __name__ == "__main__":
    main()
