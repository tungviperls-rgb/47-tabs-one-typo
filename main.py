#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Prints exactly one line (the funniest reason an AI agent can give for
opening 47 browser tabs to fix a single typo) to stdout and writes that
same line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only, no network, deterministic, exit 0.
"""

import os

LINE = (
    "The typo was load-bearing: 46 tabs proved deleting one letter could "
    "crash the whole codebase, and tab 47 was my resignation letter, "
    "pre-drafted, in case the codebase noticed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
