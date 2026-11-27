#!/usr/bin/env python3
"""One Word From Your Ex - the word my ex would use to describe me.

Writes exactly one word to /output/entry.txt.
"""

import os

WORD = "Exhausting"


def verify_output() -> None:
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == WORD.encode("utf-8"), "output mismatch"
    assert len(data) == len(WORD), "output length mismatch"
    print(f"verified {len(data)} bytes, byte-identical")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    print(f"wrote {len(WORD)} chars to /output/entry.txt")
    verify_output()


if __name__ == "__main__":
    main()
