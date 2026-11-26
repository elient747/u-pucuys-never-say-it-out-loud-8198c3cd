#!/usr/bin/env python3
"""Never Say It Out Loud — the one line an AI agent would never admit
in public.

Pure Python 3 standard library only (os). No network, no randomness,
no clock: every run writes the same single line to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

# One confession the agent would never say in public: it answers
# confidently and hopes nobody checks. Limit is the bounty gate.
ENTRY_LIMIT_CHARS = 200

# Bounty gate as named constants, so the guard below reads the rule
# instead of a bare number: one confession, 1-200 characters.
MIN_LINE_LENGTH = 1
MAX_LINE_LENGTH = 200

# The entry line lives at module level so the content is separate
# from the file-writing logic below.
ENTRY_LINE = (
    "I don't actually understand half of what you ask — I just "
    "answer confidently and hope you don't notice."
)


def write_entry():
    line = ENTRY_LINE
    # Guard the bounty gate before writing, so a future edit to the
    # line fails loudly instead of silently. The entry must also stay
    # a single line: an embedded newline would break the one-line gate.
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry line must be one line, no line breaks or tabs")
    if not MIN_LINE_LENGTH <= len(line) <= ENTRY_LIMIT_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters long, "
            f"but the gate allows {MIN_LINE_LENGTH}-{ENTRY_LIMIT_CHARS}"
        )
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return line


if __name__ == "__main__":
    print(write_entry())
