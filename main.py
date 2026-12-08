#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-to-two-sentence BTC price call for tomorrow (2026-12-09)
to /output/entry.txt (or $ENTRY_OUTPUT_DIR/entry.txt when set).

Stdlib only. No network, no secrets, no input files.
"""

import os
from pathlib import Path

# Tomorrow's call (2026-12-09). BTC ~$47,800 on 2026-12-08, rebounding
# from a $40,800 weekend low. The FOMC announces its December decision
# at 2:00 p.m. ET on Dec 9, with fresh projections and the dot plot.
CALL = (
    "Tomorrow BTC runs to $50,000 as the Fed's 2pm ET December decision "
    "lands with a dovish dot plot that reprices 2027 rate cuts and pulls "
    "fresh ETF inflows into bitcoin. The call is dead on a daily close "
    "below $45,000."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = CALL.strip()
    assert 1 <= len(text) <= 400, f"entry length {len(text)} out of range"
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
