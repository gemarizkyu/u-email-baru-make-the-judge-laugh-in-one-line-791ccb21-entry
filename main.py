#!/usr/bin/env python3
"""Make the Judge Laugh in One Line.

Writes exactly one joke line to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output). Fully deterministic: no randomness, no network,
no clock, no input files.
"""

import os


JOKE = "I asked my GPS for the meaning of life \u2014 it just said 'recalculating,' and honestly, same."


def validated_line(text: str) -> str:
    """Return the entry line, enforcing the one-line, 1-200 char rule."""
    line = text.strip()
    if not line or line.isspace():
        raise ValueError("entry must not be blank or only whitespace")
    if len(line) > 200:
        raise ValueError("entry must be at most 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def write_entry(output_dir: str, line: str) -> str:
    """Write the entry line to entry.txt and return the path."""
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return entry_path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir, validated_line(JOKE))


if __name__ == "__main__":
    main()
