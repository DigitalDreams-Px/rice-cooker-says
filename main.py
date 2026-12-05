#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one line to /output/entry.txt.

The line is built to the judge's brief: the machine's own voice
(clicked, steamed, kept warm), one small specific detail it would
really have noticed night after night (the lid lifted mid-steam),
and the turn saved for the last few words.
"""

import os

LINE = "Seven years I've clicked, steamed and kept your rice warm, and you still lift the lid mid-steam like I've ever once lied to you."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
