#!/usr/bin/env python3
"""Write the worst-advice confession as a single entry line.

The joke is built from two beats: the terrible advice itself
("never check your bank balance, it only hurts") and the bill that
arrives for following it -- rent, three forgotten gym subscriptions,
and a card declined heroically at dinner.  Keeping both beats in one
line under 140 characters is the whole assignment, so this script
validates the length and shape before writing anything, then reads
the file back to prove the write landed intact.
"""

import os
import sys
from pathlib import Path

# The entry text.  Split across two literals only for readability;
# the concatenated value is the exact single line that gets written.
LINE = (
    "I took 'never check your bank balance, it only hurts' literally; "
    "it cost me rent, three gym subscriptions, and a heroic decline at dinner."
)

MAX_CHARS = 140
OUTPUT_NAME = "entry.txt"


def validate(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the entry rules.

    Rules: non-empty, no leading/trailing padding, exactly one line
    (no embedded newline or carriage return), and at most
    ``MAX_CHARS`` characters.  Any violation raises AssertionError
    with a message naming the problem, so a bad edit fails loudly
    here instead of producing an invalid entry file.
    """
    assert line, "entry must not be empty"
    assert line == line.strip(), "entry must not have padding"
    assert "\n" not in line, "entry must be a single line"
    assert "\r" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, limit is {MAX_CHARS}"
    )
    # The confession only lands if both beats survive editing: the
    # quoted advice and at least one concrete cost of following it.
    assert "never check your bank balance" in line, "advice quote missing"
    assert "gym subscriptions" in line, "cost punchline missing"
    return line


def write_entry(out_dir: Path) -> Path:
    """Validate LINE, write it to ``out_dir/entry.txt``, verify, return path."""
    text = validate(LINE)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_NAME
    target.write_text(text + "\n", encoding="utf-8")
    # Read back so a partial or mangled write fails loudly, not silently.
    written = target.read_text(encoding="utf-8")
    assert written == text + "\n", "entry.txt content does not match LINE"
    return target


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = write_entry(out_dir)
    print(f"Wrote {len(LINE)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
