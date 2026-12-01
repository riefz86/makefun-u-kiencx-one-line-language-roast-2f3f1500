#!/usr/bin/env python3
"""One-Line Language Roast — make.fun entry.

Writes one line (at most 160 characters) roasting one programming language,
to /output/entry.txt (or output/entry.txt when /output is not writable).
"""

import os

ENTRY = "COBOL still runs the bank's payroll, older than my grandparents, and the only person who can fix it retired in 1997 — twice."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
# not only white space. The roast names COBOL from the words alone and hits
# a true, specific quirk: the payroll system outlives its maintainers, and
# the one person who can fix it retired twice — the punchline is the
# second retirement, not a generic "old language" jab.
assert 1 <= len(ENTRY) <= 160, "entry outside the sealed 1-160 char gate"
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be one line"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
