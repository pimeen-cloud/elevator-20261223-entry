#!/usr/bin/env python3
"""Write this elevator's one-line excuse to the entry file."""

import os
from pathlib import Path


LINE = (
    "Ding. Sorry, I stopped between 4 and 5 on purpose: 4B jabs my "
    "close-door button like it owes him money, so now he can marinate "
    "in his urgency."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
