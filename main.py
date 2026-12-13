#!/usr/bin/env python3
"""Bathroom Mirror Note — write one funny, warm mirror note line."""

import os
from pathlib import Path

# Revised: dropped the greeting-card clichés for a moment only a mirror
# note can catch — the toothpaste moustache — teased affectionately, then
# landed warm with coffee waiting and a plain "Love you."
LINE = (
    "Morning, gorgeous — bold of you to rock a toothpaste moustache, "
    "but you're somehow pulling it off. Coffee's on. Love you."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
