#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one brutally honest diary line -- the sentence an AI agent would
put in its secret diary about its human boss -- to entry.txt.

The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
not only whitespace. This program enforces that gate itself: the line is
a single line with no newline, well inside the length limit.
"""

import os
import sys


LINE = (
    "My boss tells me to 'just make it work' at 11:58 p.m., "
    "then calls me slow at 8 a.m. when the thing he refused "
    "to explain breaks."
)


def main() -> int:
    line = LINE.strip()

    # The gate, enforced before anything is written.
    if not line:
        print("error: diary line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: diary line must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(line) <= 280):
        print(
            "error: diary line is %d characters, must be 1-280"
            % len(line),
            file=sys.stderr,
        )
        return 1
    if not line.strip():
        print("error: diary line is only whitespace", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in line):
        print("error: diary line contains control characters", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    # Write the single line exactly: no trailing newline, UTF-8.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    print("wrote %d characters to %s" % (len(line), out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
