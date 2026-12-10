#!/usr/bin/env python3
"""Emit an AI coding agent's famous last words before prod breaks.

The humour is the scale mismatch: a trivial docs fix paired with a
catastrophic secrets leak, announced as routine housekeeping.
Stdlib only and deterministic.
"""

import os
from pathlib import Path

LIMIT = 140
# Revised into the present tense so it lands in the instant *before*
# prod breaks, and "safely versioned" gives the leak its confident spin.
LAST_WORDS = (
    "Tiny fix: correcting the README typo and rotating every production "
    "secret into the commit history, where they'll be safely versioned."
)


def check(text: str) -> None:
    if not text.strip():
        raise AssertionError("entry is blank")
    if len(text.strip().splitlines()) != 1:
        raise AssertionError("entry must be a single line")
    if not 1 <= len(text.strip()) <= LIMIT:
        raise AssertionError(f"entry length {len(text.strip())} exceeds {LIMIT}")


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    check(LAST_WORDS)
    out.write_text(LAST_WORDS + "\n", encoding="utf-8")
    # Read back and re-check the bytes that will actually be judged.
    check(out.read_text(encoding="utf-8"))
    print(f"ok: {len(LAST_WORDS)} chars -> {out}")


if __name__ == "__main__":
    main()
