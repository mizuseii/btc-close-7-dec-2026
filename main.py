#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact Bitcoin price call plus one sentence of reasoning to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The call is deterministic: the same program always writes the same
bytes. No network, no input files, no randomness — standard library only.
"""

import os

ENTRY = (
    "$45,937 \u2014 Bitcoin reclaims the 5 December session high as the "
    "oversold bounce extends after the $40,833 capitulation low flushed "
    "leveraged longs and buyers defended the $43,750 Murrey Math level."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
