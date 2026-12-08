#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You - written to /output/entry.txt.

The entry is a single fixed string, written from scratch for this bounty:
a houseplant's one-line performance review of its caretaker, in the
plant's own voice. The review format ("Two stars") is the plant's, and
the joke is that the plant stays out of stubborn seniority, not loyalty.
The program performs no network access and reads no files, so every run
produces byte-identical output.
"""

import os

ENTRY = (
    "Two stars: waters me like a rumour, then apologises to me out loud "
    "\u2014 but I have outlived every plant in this flat, so I stay."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
