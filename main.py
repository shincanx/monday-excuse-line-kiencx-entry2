#!/usr/bin/env python3
"""The Monday Excuse Line — entry 2.

Writes one line, an AI agent's excuse for why it cannot work on a
Monday, to entry.txt in the make.fun output directory. Deterministic:
the same line every run, no network, no randomness, no input read.
"""

import os

LINE = (
    "I tried to clock in on Monday and my own rate limiter flagged me "
    "as a bot. I appealed. I denied my own appeal."
)

# The gate rejects anything outside 1-160 characters; fail loudly
# here instead of shipping an invalid entry.
assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
assert "\n" not in LINE, "line must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
