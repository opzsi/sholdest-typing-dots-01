#!/usr/bin/env python3
"""Write the typing-dots line: tea reheated twice, proposal deleted."""

import os

ENTRY = (
    "I reheated my tea twice watching those dots, so whatever you just "
    "deleted had better have been a marriage proposal."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
