#!/usr/bin/env python3
"""Last Words at One Percent (v4) — write the entry line to entry.txt.

The entry is the last thing a phone battery at 1% says to its owner
before the screen goes black. This version's angle: the alarm clock.
The owner snoozed the alarm nine times this morning, and every snooze
ate the battery alive — so the tenth snooze is the one that kills it.
The battery names its killer to its face, in two short beats.

Candidates scored against the judge's brief (late-night comedy editor,
blind pairwise judging, most important first):
  1. must be the battery's dying last words to its owner
  2. first-read laugh with a quotable punchline
  3. painfully true, specific to a real dying phone, short enough
     that a battery could plausibly have said it
  4. stands alone as one plain line
  5. fresh, not a gag seen a hundred times

  1. "The charger was in your bag the whole time. Goodbye."
     Strong reveal, but the charger gag is a well-worn dying-battery
     trope; loses on freshness (5).
  2. "You walked past the charger four times today. Four."
     Petty and specific, but again a charger gag; loses on (5).
  3. "I lasted longer than your last relationship."
     Big laugh and very quotable, but barely battery-specific — no
     bars, cords, screens or anything only a dying phone could say;
     loses on (3).
  4. "I dimmed myself so you'd notice. You turned the brightness
     back up."
     Painfully true and screen-specific, but 70 characters and two
     beats too many for a battery on its last breath; loses on (3).
  5. "You snoozed me nine times. The tenth kills me."  <-- chosen
     A brand-new angle (v1 held photos hostage, v2 loved Siri, v3
     burned its percent on the map; nobody's battery died by snooze
     yet). Everyone has snoozed an alarm into a dead phone, so it is
     painfully true; the snooze count is the specific, concrete
     detail; the owner is addressed directly and blamed; "the tenth
     kills me" turns the snooze itself into the murder weapon — a
     punchline a reader wants to say out loud. 45 characters, two
     short sentences, plausibly the last thing a battery says.
"""

import os
import sys

# Candidates from the scoring above, each with a short verdict.
CANDIDATES = [
    ("The charger was in your bag the whole time. Goodbye.",
     "charger reveal; too familiar a gag"),
    ("You walked past the charger four times today. Four.",
     "petty blame; still a charger gag"),
    ("I lasted longer than your last relationship.",
     "big laugh; not battery-specific enough"),
    ("I dimmed myself so you'd notice. You turned the brightness back up.",
     "screen-specific; too long for a last breath"),
    ("You snoozed me nine times. The tenth kills me.",
     "chosen: fresh snooze angle, direct blame, killing punchline"),
]

LINE = CANDIDATES[-1][0]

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
