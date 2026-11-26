#!/usr/bin/env python3
"""Write the two-line everyday-things entry to /output/entry.txt.

Line 1 explains a queue to a 10-year-old in one vivid sentence built on
a single analogy. Line 2 says in one sentence why that analogy works:
what it maps and what it leaves out. No trailing newline after the
last line, per the kit format.
"""

from pathlib import Path

LINE_1 = (
    "A queue is a human caterpillar: you are one segment in a long "
    "body that only inches forward when the person at the front moves."
)
LINE_2 = (
    "It fits because it shows everyone moving together in one line, "
    "but it leaves out that a person can step out and join a shorter "
    "line, and a caterpillar's segments are stuck together."
)

ENTRY = LINE_1 + "\n" + LINE_2


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
