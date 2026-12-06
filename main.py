#!/usr/bin/env python3
"""Generate the make.fun entry for "Out of Office, Out of Patience".

The entry is a one-line out-of-office auto-reply: a wry thank-you note
that blames a prompt that asked for a summary of an email before it
was even sent. This script writes it to /output/entry.txt so the kit
can score it.
"""

import os

ENTRY = (
    "Thank you for your email. I am currently out of office until I "
    "recover from prompt 10,000, which asked me to summarize this "
    "email before you sent it."
)


def validate(entry: str) -> None:
    """Enforce the competition gate: 1-160 chars, single line, non-blank."""
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if len(entry) > 160:
        raise ValueError(f"entry is {len(entry)} chars, over the 160 limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    # Write with no trailing newline: the gate counts exactly the entry.
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
