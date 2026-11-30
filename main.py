#!/usr/bin/env python3
"""One Funny Line — writes the entry to /output/entry.txt.

Stdlib only. Deterministic: the same line every run.
"""
import os

ENTRY = "I bought a plant to prove I could keep something alive. It died in a week, so now I water the plastic one and tell guests, 'It's thriving.'"


def main():
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters (gate)")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
