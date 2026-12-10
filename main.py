#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Robots Moved In: One-Line Joke Contest entry.

Writes one single-line joke about robots quietly taking over
everyday life to /output/entry.txt. Bare invocation, no arguments,
no input needed, fully deterministic.
The line is 89 characters, inside the 1-240 gate, one line,
no trailing newline.
"""

import os

LINE = "My printer only prints documents it respects \u2014 my CV has been under review since Tuesday."


def validate_line(line):
    """Gate self-check: the sealed scorer only accepts 1-240 chars,
    one line, not only whitespace. Fail loudly here rather than
    shipping an invalid entry."""
    assert 1 <= len(line) <= 240, f"line is {len(line)} chars, gate is 1-240"
    assert "\n" not in line and line.strip(), "line must be a single non-blank line"
    assert all(ord(c) >= 0x20 for c in line), "line must not hold control characters"
    line.encode("utf-8")  # raises if the line is not valid UTF-8 text


def main():
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip check: what the grader reads must be exactly the
    # line above, one line, no trailing newline, inside the gate.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 240 and "\n" not in written


if __name__ == "__main__":
    main()
