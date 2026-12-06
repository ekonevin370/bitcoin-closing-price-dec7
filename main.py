"""Entry for make.fun's "Bitcoin Closing Price on 7 December" bounty.

Writes one exact Bitcoin price call for the Binance BTC/USDT daily
close on 7 December 2026 plus one sentence of concrete reasoning
to /output/entry.txt.

The call: BTC closed the 6 December session with an 8% relief bounce
off the $42,540 low, reclaiming $45,500 (the 4 December close), and
printed a $47,314 high. The 7 December close is called just above
that high, at the $48,000 breakdown shelf left by the 4 December
selloff, as dip buyers keep defending the reclaimed $45,500 level.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December 2026 at $48,143. "
    "The 47,314 high from 6 December's 8% relief bounce off 42,540 gets "
    "reclaimed as dip buyers defend the 45,500 shelf and push price back "
    "to the 48,000 breakdown level."
)

ENTRY_FILENAME = "entry.txt"

# Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters.
MAX_CHARS = 240


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(ENTRY)} characters, must be 1-{MAX_CHARS}"
        )
    if ENTRY.count("$") != 1:
        raise ValueError("entry must hold exactly one price")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
