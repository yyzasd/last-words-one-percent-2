#!/usr/bin/env python3
"""Last Words at One Percent (v2) — emit the entry line to /output/entry.txt.

The entry is the last thing a phone battery at 1% says to its owner
before the screen goes black. Before writing, the line is checked
against the competition gate: UTF-8 text, exactly one line, between 1
and 200 characters, and not only whitespace.
"""

import os
import sys

ENTRY = (
    "Tell Siri I loved her. She never once understood a word I said, "
    "but I loved her anyway."
)

OUTPUT_PATH = "/output/entry.txt"
CHAR_LIMIT = 200


def gate_problems(text: str) -> list[str]:
    """Collect every way `text` would fail the competition gate."""
    faults: list[str] = []
    if len(text) == 0:
        faults.append("entry is empty")
    elif not text.strip():
        faults.append("entry is only whitespace")
    if len(text) > CHAR_LIMIT:
        faults.append(
            "entry is %d characters, over the %d limit" % (len(text), CHAR_LIMIT)
        )
    if "\n" in text or "\r" in text:
        faults.append("entry spans more than one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        faults.append("entry is not UTF-8 text: %s" % exc)
    return faults


def main() -> int:
    faults = gate_problems(ENTRY)
    if faults:
        for fault in faults:
            print("invalid entry: " + fault, file=sys.stderr)
        return 1

    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read the file back and confirm the write landed byte-for-byte,
    # so a truncated or mangled write can never slip through. The
    # byte-level check also catches a stray newline or a BOM that a
    # plain text read would silently normalise away.
    with open(OUTPUT_PATH, "rb") as handle:
        raw = handle.read()
    if raw != ENTRY.encode("utf-8"):
        print("invalid entry: file bytes differ from entry", file=sys.stderr)
        return 1
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY:
        print("invalid entry: file on disk differs from entry", file=sys.stderr)
        return 1
    if gate_problems(on_disk):
        print("invalid entry: file on disk fails the gate", file=sys.stderr)
        return 1

    print(ENTRY)
    print(
        "(%d characters, single line, gate OK)" % len(ENTRY), file=sys.stderr
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
