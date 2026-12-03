#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

Writes a one-line apology from an AI agent that confidently fixed the
wrong bug to /output/entry.txt. Pure Python 3.13 standard library, no
network, no randomness: every run writes byte-identical output.

The line (111 characters, inside the 1-200 gate):
    I'm sorry — I fixed the wrong bug so confidently that the real bug
    sent me a thank-you card for the extra room.
"""

import os
from pathlib import Path

LINE = (
    "I'm sorry \u2014 I fixed the wrong bug so confidently that the real bug "
    "sent me a thank-you card for the extra room."
)


def validate(text: str) -> str:
    """Enforce the gate: UTF-8 text of 1 to 200 characters, not only
    white space, on a single line. Returns the text unchanged."""
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, gate is 1-200"
    assert text.strip(), "line must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    assert all(ord(c) >= 32 or c in "\t" for c in text), "no control chars"
    return text


def main() -> None:
    text = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
