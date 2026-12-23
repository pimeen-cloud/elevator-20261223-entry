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
    # Treat an empty MAKEFUN_OUTPUT_DIR the same as unset, and fall back
    # to a local ./output directory when the default /output is not
    # writable (e.g. running outside the make.fun sandbox).
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(configured) if configured else Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
