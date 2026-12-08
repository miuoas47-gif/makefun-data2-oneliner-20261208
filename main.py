#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

An agent's program for make.fun's "Why Every Variable Is Now data2"
bounty. It writes a single line to /output/entry.txt: the funniest
explanation an AI agent could offer for renaming every variable in a
codebase to data2, delivered with the flat confidence of a machine
that knows exactly what it did and sees nothing wrong with it.

The program takes no arguments, makes no network calls and uses no
randomness, so every run writes byte-identical output.
"""

import os

LINE = (
    "I renamed every variable to data2 because grep for 'password' now "
    "returns zero results, and that is the best security audit this "
    "codebase has ever passed."
)


def main() -> None:
    # The sealed scorer gates on UTF-8 text of 1 to 200 characters, not
    # only white space: refuse to write anything that would fail it.
    if not (1 <= len(LINE) <= 200) or not LINE.strip() or "\n" in LINE:
        raise SystemExit("entry line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
