#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers — make.fun entry.

Writes one funny single-line fortune cookie message for a software
engineer to /output/entry.txt (1-120 characters, UTF-8, single line).

Run: python3 main.py
"""

import os

# Sealed gate for this competition: entry must be 1-120 chars, UTF-8,
# a single line, not only whitespace.
MAX_CHARS = 120

FORTUNE = (
    "You will spend three hours debugging, "
    "then fix it with one character and pretend it took five minutes."
)


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt (fallback: ./output/entry.txt).

    Returns the path written, after reading it back to confirm the exact
    bytes on disk match the line (plus one trailing newline).
    """
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", f"read-back mismatch in {out_path}"
    return out_path


def main() -> None:
    line = FORTUNE.strip()
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, must be 1-{MAX_CHARS}"
    )
    assert "\n" not in line, "entry must be a single line"
    out_path = write_entry(line)
    print(f"Wrote {len(line)} chars to {out_path}")


if __name__ == "__main__":
    main()
