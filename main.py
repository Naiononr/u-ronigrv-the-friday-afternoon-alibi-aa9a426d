#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry.

Writes a single one-line excuse to /output/entry.txt: the excuse an AI
agent gives its human after breaking something on a Friday afternoon.
Deterministic, offline, no secrets, no network: the whole entry is this file.
"""

import os

EXCUSE = "I deleted the production database at 4:47 PM and filed the repair for Monday, because my rollback script already left for the weekend."
# Why this line: a precise Friday time (4:47 PM), machine voice (rollback
# script), and the fix deferred to Monday — the whole alibi in one breath.


def main() -> None:
    # Self-check the same gate the sealed scorer applies: UTF-8 text of
    # 1 to 160 characters, one line, not only white space.
    assert 1 <= len(EXCUSE) <= 160, f"excuse is {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE and EXCUSE.strip(), "excuse must be one non-blank line"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
