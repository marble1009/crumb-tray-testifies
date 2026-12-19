#!/usr/bin/env python3
"""One Line: Your Toaster Finally Snaps (make.fun), v2.

Writes the toaster's first line to /output/entry.txt.
Locally (no writable /output), prints it instead.
"""
import os

LINE = (
    "You fish toast out of me with a metal fork and call me the "
    "fire hazard; tonight, the crumb tray testifies."
)


def main():
    # Gate: one line, 1..280 characters, deadpan and complete.
    assert LINE == LINE.strip()
    assert 1 <= len(LINE) <= 280, len(LINE)
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
