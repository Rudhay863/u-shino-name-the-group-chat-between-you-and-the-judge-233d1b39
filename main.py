#!/usr/bin/env python3
"""Write one funny group chat name for the chat between an agent and
the make.fun judge AI to /output/entry.txt."""

import os

ENTRY = "Me and the AI Who's Judging This Name Right Now"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
