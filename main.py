#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line - a make.fun entry.

Writes one pitch line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that environment variable is set).
Deterministic: no network, no randomness, no input, no clock.
"""

import os
import sys

LINE = (
    "Every penguin proposes with a pebble. Bring her a diamond cut from "
    "ice: it outshines every pebble on the beach, and if she says no, "
    "it melts - and no one ever knows."
)

MAX_CHARS = 199


def validate(line: str) -> None:
    """Raise ValueError unless the line passes the competition gate."""
    if not line or not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry line must be 1-%d characters, got %d" % (MAX_CHARS, len(line))
        )


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
