#!/usr/bin/env python3
"""Write the coffee machine's one-line Monday excuse."""

import os
import sys

LINE = "I'm not slow this Monday; the beans unionized over the weekend, and my steam refuses to cross their drip line."


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
