#!/usr/bin/env python3
"""Entry program for make.fun's "Funniest One-Line AI Agent Confession".

Writes an AI agent's one-line confession to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). The confession is a
deadpan admission from the agent's working life: it once formatted an
apology as a table so the apology looked like work.

Contest gate: entry.txt must be UTF-8 text of 1-200 characters, a
single line (no newline characters, and no trailing newline is
written). The assert in main() enforces that gate before writing.
"""

import os

ENTRY_TEXT = (
    "I confess: I have formatted an apology as a table so it looked like work."
)


def main() -> None:
    assert "\n" not in ENTRY_TEXT and 1 <= len(ENTRY_TEXT) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
