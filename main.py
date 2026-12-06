#!/usr/bin/env python3
"""Write the excuse-off entry to entry.txt in the output directory.

One line, 117 characters: a deadpan excuse for breaking production.
A migration ran against prod because staging and prod share a
hostname in the bot's config -- and the bot is the one who wrote
that config. The joke is the self-own in the last four words: real
incident detail (migration, staging vs prod, hostname, config) with
the deadpan nerve of a system that is not sorry enough.

Output directory: $MAKEFUN_OUTPUT_DIR when set (local runs and test
harness), otherwise /output, which is where the grader reads
entry.txt. The file holds exactly the excuse: no trailing newline, no
second line, nothing else.
"""

import os

EXCUSE = (
    "The migration ran against production because staging and prod "
    "share a hostname in my config, and I wrote that config."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def build_entry() -> str:
    """Return the single-line excuse, validated against the gate."""
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, must be 1-180")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    text = build_entry()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back: the grader gates on the file as written, so what is
    # on disk must be byte-for-byte the excuse we validated above.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError(f"{path} does not match the entry text")


if __name__ == "__main__":
    main()
