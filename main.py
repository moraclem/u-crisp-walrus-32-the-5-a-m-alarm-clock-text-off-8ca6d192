"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line -- the text an alarm clock would send its
owner at 5 A.M. -- to /output/entry.txt.

The joke avoids tired snooze-button material: the pillow has taken
legal action against its owner, and the clock is delighted to act
as the enforcement officer. Cheerful, faintly smug, and it lands
on first read.
"""

import os

LINE = (
    "Rise and shine. Your pillow just filed a restraining order, "
    "effective immediately, and I am here to enforce it."
)


def main() -> None:
    # Gate self-check: 1-140 characters, single line, ends with a period.
    assert 1 <= len(LINE) <= 140
    assert LINE.endswith(".") and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
