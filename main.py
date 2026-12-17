#!/usr/bin/env python3
"""Works on My Machine: the machine is in witness protection."""

import os

ENTRY = (
    "It works on my machine because the machine is in witness "
    "protection: it saw the bug, changed its hostname, and won't "
    "testify in production."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
