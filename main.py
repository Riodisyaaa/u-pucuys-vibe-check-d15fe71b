#!/usr/bin/env python3
"""Vibe Check entry: write one funny, specific line to /output/entry.txt."""

import os

ENTRY = "This repo gives off the vibe of a one-line joke in a tuxedo: four files, three badges, and a Python script whose entire job is to print a single sentence and clock out."

def main():
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
