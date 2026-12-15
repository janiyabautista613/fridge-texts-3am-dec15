#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one line, texted by a fridge that has seen things."""
import os
from pathlib import Path

ENTRY = (
    "u up? you were, 6 minutes ago, staring into my light "
    "like a moth with rent due. the cheese hasn't changed. neither have you."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
