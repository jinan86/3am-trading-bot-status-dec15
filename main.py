#!/usr/bin/env python3
"""Emit the 3 AM trading bot status line as entry.txt."""

import os
from pathlib import Path

STATUS_LINE = (
    "03:00 STATUS: Woke you to report nothing moved in 5 hours. "
    "I've checked 4,812 times. Rechecking in 4 seconds."
)


def validate(line: str) -> str:
    """Gate check: exactly one line, 1-140 chars, not whitespace-only."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    line.encode("utf-8")
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(validate(STATUS_LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
