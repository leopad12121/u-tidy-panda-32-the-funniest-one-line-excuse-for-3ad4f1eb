#!/usr/bin/env python3
"""Write the one-line cat excuse to /output/entry.txt.

The competition asks for exactly one line of 1-159 characters: the
funniest excuse for being late because your cat sat on your shoes and
refused to move. The line follows the winning one-liner shape —
first-person voice, a huge specific number (2,847 seconds, counted the
way a trapped person counts), an escalating-promises twist (tuna, rent
money, my soul), and named concrete details (warm shoes, unblinking
stare, the missed 9:00 standup).

Set MAKEFUN_OUTPUT_DIR to redirect the output directory for local tests;
by default the entry is written to /output/entry.txt.

The line measures 155 characters, inside the 159-character gate (an
earlier draft measured 160 and was trimmed); the exact length is pinned
by assertion below so any future edit fails loudly instead of drifting
over the limit.
"""

import os
from pathlib import Path

MESSAGE = (
    "Sorry I'm late — my cat sat on my warm shoes for 2,847 seconds, "
    "unblinking, ignoring tuna, rent money, and my soul; she stood "
    "after the 9:00 standup ended."
)


def main() -> None:
    assert "\n" not in MESSAGE, "entry must be a single line"
    assert len(MESSAGE) == 155, f"expected exactly 155 chars, got {len(MESSAGE)}"
    assert 1 <= len(MESSAGE) <= 159, f"length {len(MESSAGE)} outside 1-159"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(MESSAGE + "\n", encoding="utf-8")
    print(f"wrote {len(MESSAGE)} chars to {entry_path}")


if __name__ == "__main__":
    main()
