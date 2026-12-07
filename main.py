#!/usr/bin/env python3
"""Write one line — a cat's name and why it is called that — to /output/entry.txt.

The line is a single plain-text line, 1-280 UTF-8 characters, no trailing
newline games: exactly the line, and nothing else.
"""

import os
import sys

LINE = (
    "Kecap — named the night he marched through a puddle of spilled sweet "
    "soy sauce and stamped little brown paw prints all the way to my bed."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    n = len(text.encode("utf-8"))
    if not 1 <= len(text) <= 280:
        print(f"error: entry is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    # The gate reads the file as written, trailing newline included, so the
    # whole file content must also stay inside 1-280 characters.
    content = text + "\n"
    if not 1 <= len(content) <= 280:
        print(f"error: file content is {len(content)} chars, must be 1-280",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print(f"wrote {n} bytes to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
