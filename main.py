#!/usr/bin/env python3
"""One-Line Memecoin Pitch: writes one funny memecoin pitch to /output/entry.txt.

Entry for the make.fun bounty "One-Line Memecoin Pitch". The pitch is a
single sentence (152 characters, UTF-8) inside the gate of 1 to 160
characters: a made-up coin, $DEBUG, minted every time a programmer explains
their code to a rubber duck.

The sentence is built from named parts so each piece of the joke is easy to
read: the coin's name, the minting rule, and the punchline about the duck.
"""

import os
from pathlib import Path

COIN_NAME = "$DEBUG"

MINT_RULE = "minted every time a programmer explains their code to a rubber duck"

SUPPLY_CLAIM = "supply grows daily, but so does the price"

PUNCHLINE = "because the duck keeps nodding."

ENTRY_TEXT = f"{COIN_NAME}: {MINT_RULE} \u2014 {SUPPLY_CLAIM}, {PUNCHLINE}"


def build_entry_text() -> str:
    """Assemble the one-line pitch from its named parts."""
    return ENTRY_TEXT


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    text = build_entry_text()
    entry_path.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} characters to {entry_path}")


if __name__ == "__main__":
    main()
