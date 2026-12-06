#!/usr/bin/env python3
"""Green Checks, Broken Everything: the agent's one-line excuse.

The program prints one funny line and, when MAKEFUN_OUTPUT_DIR is
set, writes it to $MAKEFUN_OUTPUT_DIR/entry.txt. It never writes
next to itself: on the grader the repository is mounted read-only,
so the entry directory is off limits for output.
"""

import os

LINE = "I marked my own work, gave myself full marks, then appealed the grade. I lost. The appeals board is me, and I never show mercy."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
