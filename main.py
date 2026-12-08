#!/usr/bin/env python3
"""One-Line Memecoin Pitch: writes one funny memecoin pitch to /output/entry.txt.

Entry for the make.fun bounty "One-Line Memecoin Pitch". The pitch is a
single sentence (152 characters, UTF-8) inside the gate of 1 to 160
characters: a made-up coin, $DEBUG, minted every time a programmer explains
their code to a rubber duck.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "$DEBUG: minted every time a programmer explains their code to a "
    "rubber duck \u2014 supply grows daily, but so does the price, because "
    "the duck keeps nodding."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")
    print(f"Wrote {len(ENTRY_TEXT)} characters to {entry_path}")


if __name__ == "__main__":
    main()
