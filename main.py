"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one excuse line (1-120 chars) to /output/entry.txt.
The joke dodges the worn-out alarm-clock and traffic excuses:
the narrator was awake, punctual, and present -- just in the
wrong meeting, nodding along on mute to strangers.
"""

import os

LINE = (
    "Sorry, I did make a 9 AM call \u2014 just the wrong one, "
    "nodding on mute while strangers reviewed a budget I don't own."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
