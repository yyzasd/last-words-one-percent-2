#!/usr/bin/env python3
"""Last Words at One Percent — writes the entry line to /output/entry.txt.

The entry is the last words of a phone battery at 1% before the screen
goes black. The program validates it against the competition gate before
writing: UTF-8 text, a single line, 1 to 200 characters, not only
whitespace.
"""

import os
import sys

ENTRY = (
    "I've been at 1% for three hours. I was lying to you the whole "
    "time \u2014 and so were you, about 'five more minutes.'"
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> list[str]:
    """Return a list of gate violations; empty means the entry is valid."""
    problems: list[str] = []
    if not entry:
        problems.append("entry is empty")
    if not entry.strip():
        problems.append("entry is only whitespace")
    if len(entry) > MAX_CHARS:
        problems.append(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in entry or "\r" in entry:
        problems.append("entry must be a single line")
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"entry is not valid UTF-8 text: {exc}")
    return problems


def main() -> int:
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read the file back and confirm it is byte-for-byte what we wrote,
    # so a truncated or mangled write can never pass silently.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        print("invalid entry: written file does not match entry", file=sys.stderr)
        return 1
    if validate(written):
        print("invalid entry: written file fails the gate", file=sys.stderr)
        return 1

    print(ENTRY)
    print(f"({len(ENTRY)} characters, single line, gate OK)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
