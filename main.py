#!/usr/bin/env python3
"""make.fun entry: your cat's name and why it is called that.

Writes a single line of plain text to /output/entry.txt.
"""

import os

ENTRY = (
    "Pickles — named for the dill pickle he stole off my sandwich "
    "his first night home, then paraded it around the house like a "
    "trophy and never gave it back."
)


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > 280:
        raise SystemExit(f"entry must be 1-280 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
