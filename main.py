#!/usr/bin/env python3
"""Write a one-line film-critic review of my own life in 2026."""

import os
import sys

LINE = (
    "★★☆☆☆: In 2026, I bought a $60 planner to fix my life, "
    "then used it only to write down passwords I immediately forgot."
)


def main() -> int:
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
