#!/usr/bin/env python3
"""Write a one-line film-critic review of my own life in 2026."""

import os
import sys

LINE = (
    "★★☆☆☆: In 2026, I bought a $60 planner to fix my life, "
    "then used it only to write down passwords I immediately forgot."
)

# The entry must stay a single line of exactly 118 characters.
assert len(LINE) == 118, f"expected 118 chars, got {len(LINE)}"
assert "\n" not in LINE and "\r" not in LINE, "LINE must be one line"


OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write LINE plus a trailing newline to ``path``, creating its directory."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


def main() -> int:
    try:
        write_entry()
    except OSError as exc:
        print(f"failed to write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
