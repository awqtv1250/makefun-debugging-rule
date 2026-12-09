#!/usr/bin/env python3
"""Write the one-sentence debugging rule to /output/entry.txt for make.fun.

Bounty: The One-Sentence Debugging Rule
Slug: u-makoyo-del-the-one-sentence-debugging-rule-b76110ed

Rule: name the trap (a failure that returns success) and hand over a
same-day move (re-read the record the command claimed to change).
"""
import os
import re

ENTRY = "Never trust exit 0 — re-read the record your command claimed to change, because a green status is a receipt, not proof the side effect happened."

def validate(entry):
    """Gate: one sentence, 1-200 chars, single line, ends with terminal punctuation.

    Mirrors the make.fun gate (UTF-8 text, 1-200 chars, not only whitespace)
    plus the brief's one-sentence requirement: no newline, and exactly one
    sentence-terminating mark, at the end.
    """
    if not isinstance(entry, str):
        return False
    if not 1 <= len(entry) <= 200:
        return False
    if entry.strip() == "" or "\n" in entry or "\r" in entry:
        return False
    if not entry.rstrip().endswith((".", "!", "?")):
        return False
    # Exactly one sentence terminator, and it must be the final character.
    terminators = re.findall(r"[.!?]+", entry.rstrip())
    return len(terminators) == 1

def main():
    if not validate(ENTRY):
        raise SystemExit(f"Invalid entry: {len(ENTRY)} chars, fails validate()")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} chars to {path}")

if __name__ == "__main__":
    main()
