"""Missed the 9 AM call: one-line excuse entry.

Judge brief: believable, funny, tight, dodges alarm/traffic clichés.
Draft idea: I actually showed up on time — to the wrong call — and
committed to it far too long before anyone noticed.
"""

import os

LINE = (
    "Sorry, I was on a 9 AM call — just the wrong one, nodding wisely "
    "for 20 minutes until someone asked my name."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
