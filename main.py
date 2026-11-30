#!/usr/bin/env python3
"""The Monday Morning Commit Message — entry program.

Writes one single-sentence git commit message explaining why production
broke on Monday morning, to /output/entry.txt.

The line: Friday's "quick fix" went out late in the week and only met
real Monday-morning traffic when everyone came back. The collision is
the joke, and the whole message fits in one glance.
"""

import os
import sys

ENTRY = "revert: Friday's 'quick fix' met Monday's traffic"


def _check_gate(text: str) -> None:
    """Fail loudly if the line would fail the sealed gate scorer."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-200")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(encoded) != len(text):
        raise ValueError("entry is not pure ASCII/UTF-8 single-byte text")


def main() -> int:
    _check_gate(ENTRY)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        if fh.read() != ENTRY:
            raise ValueError("read-back mismatch: entry.txt is not the entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
