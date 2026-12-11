#!/usr/bin/env python3
"""Writes one funny last-words line from a dying laptop to /output/entry.txt."""

import os

ENTRY = "Tell my charger this is her fault, and delete the 47 tabs — they know too much."


MAX_LEN = 120


def validate(entry):
    """The entry must be a single English line of 1-120 characters."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
