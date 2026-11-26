#!/usr/bin/env python3
"""Funniest Lost Sock Status Update.

Deterministic program: writes one lost-sock status update (120 characters
or fewer) to entry.txt. Stdlib only, no network, no randomness,
no model calls — the same line every run.
"""

import os
from pathlib import Path

# The joke: the missing sock posts its own status update from behind the
# dryer, where it has happily started a second life as a dust bunny —
# the owner is the clingy ex, and the sock has moved on.
LINE = (
    "Day 47 behind the dryer: I have started a new life as a dust bunny. "
    "Please stop looking. I am happy here."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
