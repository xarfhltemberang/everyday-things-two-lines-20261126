#!/usr/bin/env python3
"""Write the two-line everyday-things entry to /output/entry.txt.

Line 1 explains a queue to a 10-year-old in one vivid sentence built on
a single analogy. Line 2 says in one sentence why that analogy works:
what it maps and what it leaves out. No trailing newline after the
last line, per the kit format.
"""

from pathlib import Path

LINE_1 = (
    "A queue is a human caterpillar: each person is one segment, "
    "and the whole creature only moves when the head at the front "
    "inches forward."
)
LINE_2 = (
    "It works because it maps how everyone shuffles forward together "
    "in single file and waits for the front, but it leaves out that "
    "the people in a queue can talk, leave, or pick a different line, "
    "which a caterpillar's segments cannot."
)

ENTRY = LINE_1 + "\n" + LINE_2


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
