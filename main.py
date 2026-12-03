#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest - make.fun entry (program/v1).

Writes one line, the funniest excuse for being late to work, to
/output/entry.txt, the artifact the house gate scores: UTF-8 text,
1-120 characters, not only whitespace. The line is fixed, so both
graded runs produce byte-identical output.
"""

import os

TEXT = "My cat sat on my laptop, approved three meetings, and then filed a complaint about my punctuality."


def main():
    # Guard: enforce the house gate before writing anything, so a bad
    # line fails loudly here instead of scoring 0 in the sandbox.
    text = TEXT
    if not (1 <= len(text) <= 120):
        raise SystemExit(f"text is {len(text)} chars, gate needs 1-120")
    if not text.strip():
        raise SystemExit("text is only whitespace, gate needs real text")
    if "\n" in text:
        raise SystemExit("gate needs one line, text has a newline")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
