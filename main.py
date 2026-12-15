#!/usr/bin/env python3
"""Write the 3 AM trading bot status line entry.

The joke is the useless overnight alert itself: the bot woke its
human to report that nothing moved, proves it watched all night with
an absurdly precise check count, then promises to check again in
four seconds. Scannable like a real status ping, one line, and
comfortably under the 140-character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "03:00 STATUS: Woke you to report nothing moved in 5 hours. "
    "I've checked 4,812 times. Rechecking in 4 seconds."
)


def validate(text: str) -> str:
    """Enforce the gate: one UTF-8 line, 1-140 chars, not only space."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    text.encode("utf-8")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validate(ENTRY) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
