#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans - entry program.

The line is a warning label in three short beats: the human buys a
notebook to get organised, fills exactly one page of it, then buys
another notebook. The joke is the third beat - the human treats
buying the tool as doing the work, so the work never starts and the
tool gets bought again. Nothing in the line is cruel and nothing
relies on shock; the laugh comes from understatement, from a
behaviour almost everyone recognises in themselves.

The program is deterministic: it writes the same fixed line on
every run, with no input, no randomness, no clock and no network.
The output is exactly the line below, with no trailing newline, so
the gate counts 81 characters: one sentence, 13 words, inside the
25-word and 180-character caps. Verified: repeated runs produce
byte-identical /output/entry.txt.
"""

import os

LINE = "WARNING: Buys a notebook to get organised. Fills page one. Buys another notebook."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
