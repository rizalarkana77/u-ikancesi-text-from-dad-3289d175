#!/usr/bin/env python3
"""Text From Dad — one-line entry for the make.fun bounty.

Writes a single short line (153 characters, limit 160): the reply a dad
sends back to his kid. The joke is a callback: the kid is "finding
yourself", so Dad addresses the found self directly with a chore list —
check the oil, call Grandma, and return the ladder that has itself been
"finding itself" in the kid's garage since March. Unsolicited advice,
blunt logistics, zero small talk: unmistakably a dad with a phone.
"""

import os
from pathlib import Path

LINE = (
    "Mom says you're finding yourself. Tell yourself to check the oil, "
    "call Grandma, and return my ladder—it's been finding itself in "
    "your garage since March."
)


def main() -> None:
    # Competition cap is 160 characters; the line sits at 153.
    assert len(LINE) <= 160, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
