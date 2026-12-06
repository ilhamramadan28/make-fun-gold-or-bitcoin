#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line (<=140 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt:
a pick between gold and Bitcoin as the better store of value a year
from today, with a concrete, economically literate reason.
"""
import os

LINE = (
    "Bitcoin: a year out, fixed 21M supply beats gold's ~1.5% "
    "mine growth as ETF flows absorb coins - even after a 40% "
    "drawdown, scarcity wins."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
