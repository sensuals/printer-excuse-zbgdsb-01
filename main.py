"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

Writes the entry line to /output/entry.txt for the make.fun program/v1
harness. The printer speaks in first person: one concrete petty detail,
a specific grudge, and the punchline in the back half of the line.
"""

import os

ENTRY = (
    "300 tax forms, your vows, and one resignation later, you zipped "
    "your jacket and said 'quick print'; I jammed it: exits are my department."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
