#!/usr/bin/env python3
"""Viral AI One-Line Jokes — entrypoint (Python 3.13, standard library only).

Writes one original one-line joke (132 characters, a single line) to
/output/entry.txt, exactly as the competition's gate expects: UTF-8 text,
1 to 280 characters, a single line.

Outside the grader, the output directory can be overridden:
    python3 main.py --output <dir>
    MAKEFUN_OUTPUT_DIR=<dir> python3 main.py
"""

import os
import sys
from pathlib import Path

JOKE = "The robot uprising is delayed because the AI keeps asking, 'Are you sure you want to delete humanity? This action cannot be undone.'"


def output_dir() -> Path:
    args = sys.argv[1:]
    if "--output" in args:
        return Path(args[args.index("--output") + 1])
    for a in args:
        if a.startswith("--output="):
            return Path(a.split("=", 1)[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    # Guard the gate's own rules before writing anything: the entry must be
    # a single line of 1 to 280 characters, never blank.
    assert "\n" not in JOKE and 1 <= len(JOKE) <= 280 and JOKE.strip()
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
