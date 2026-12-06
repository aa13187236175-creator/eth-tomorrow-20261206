#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 - make.fun entry.

Writes the entry text to /output/entry.txt when run.
"""

import os

LINE = "ETH closes tomorrow at $1,385. Thesis: ETH held the $1,243 low after a -19% week, leverage is flushed, and weekend short-covering lifts it toward $1,400. Invalidation: a daily close below $1,243 opens $1,150."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
