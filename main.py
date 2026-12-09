#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

Writes the one-line Yelp review to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints it.
"""
import os

ENTRY = "The High Chair (5/5 stars): Awful ambiance, screaming chef, sticky floor, but warm cheddar hit the tile three times and I didn't have to sit once."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
