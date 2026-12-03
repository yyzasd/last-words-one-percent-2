#!/usr/bin/env python3
"""Last Words at One Percent (v3) — write the entry line to entry.txt.

The entry is the last thing a phone battery at 1% says to its owner
before the screen goes black. This version's angle: the battery spends
its final percent loading the map for its owner, and the owner is
still lost anyway — a selfless sacrifice undercut by a petty punchline.
"""

import os
import sys

LINE = "I burned my last percent loading the map. You're still lost."

MAX_CHARS = 200


def problems(text):
    """Return a list of gate failures for `text`, empty when it passes."""
    found = []
    if not text:
        found.append("entry is empty")
    elif text.strip() == "":
        found.append("entry is only whitespace")
    if len(text) > MAX_CHARS:
        found.append("entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    for ch in text:
        if ch in "\r\n":
            found.append("entry must be a single line")
            break
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as err:
        found.append("entry is not valid UTF-8: %s" % err)
    return found


def entry_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    bad = problems(LINE)
    if bad:
        for item in bad:
            print("entry rejected: " + item, file=sys.stderr)
        return 1

    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)

    with open(path, "rb") as fh:
        written = fh.read()
    if written != LINE.encode("utf-8"):
        print("entry rejected: bytes on disk differ from entry", file=sys.stderr)
        return 1
    if problems(written.decode("utf-8")):
        print("entry rejected: file on disk fails the gate", file=sys.stderr)
        return 1

    print(LINE)
    print("%d characters, one line, gate OK" % len(LINE), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
