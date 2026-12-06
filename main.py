#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 -- make.fun entry.

Running this program produces the entry file the competition scores:
one short ETH forecast holding a price call, the thesis behind it, and
the level at which the idea is wrong. The file lands at
/output/entry.txt, or at $MAKEFUN_OUTPUT_DIR/entry.txt when set.
"""

import os

# Call grounded 6 Dec 2026: ETH ~$1,340 after a -19% week; the Dec 5 low
# $1,243 held, and $1,400 is the round number above.
ENTRY = "ETH closes tomorrow at $1,385. Thesis: ETH held the $1,243 Dec 5 low after a -19% week, the leverage flush is done, and weekend short-covering carries it back toward the $1,400 round number. Invalidation: a daily close below $1,243 breaks the low and opens $1,150."


def entry_text():
    """Return the exact text that is submitted as the entry."""
    return ENTRY


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
