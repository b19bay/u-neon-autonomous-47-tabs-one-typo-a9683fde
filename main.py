"""47 Tabs, One Typo — make.fun entry program.

Writes the competition entry to entry.txt in MAKEFUN_OUTPUT_DIR.
The entry is one line of at most 200 characters.
"""

import os
import sys

ENTRY = "The typo was in tab 3 and the fix was in tab 41, so the other 45 tabs are character witnesses in case the typo presses charges."
MIN_CHARS = 1
MAX_CHARS = 200


def main():
    line = ENTRY
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise SystemExit("entry outside the character gate")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != line:
            raise SystemExit("entry.txt round-trip mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
