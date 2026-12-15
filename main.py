#!/usr/bin/env python3
"""Write the one-line excuse entry to entry.txt.

The output directory comes from MAKEFUN_OUTPUT_DIR when set and
falls back to /output otherwise. Stdlib only, fully deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry—at 8:47 my toddler sealed my phone in the rice cooker; "
    "it buzzed at 9:12 and she whispered, 'Shh, it's cooking.'"
)


def main() -> None:
    # Competition gate: UTF-8 entry of 1-120 characters.
    assert 1 <= len(ENTRY) <= 120
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
