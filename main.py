#!/usr/bin/env python3
"""One line to your boss you'd never send.

The joke needs one exact moment, not a generic complaint: a named
boss, a late-night timestamp, and evidence that the 'urgent' fix
was his own mistake all along.
"""

import os


def scene() -> str:
    """The moment: a reply-all long after hours, on a thrice-rebuilt deck."""
    return (
        "Dave, at 11:47pm you replied-all 'quick tweak?' to the deck "
        "I'd rebuilt 3 times since 9am"
    )


def twist() -> str:
    """The turn: the tweak undoes his own typo, flagged hours earlier.

    The closing two words are the evidence beat — proof the narrator
    kept receipts — which lands harder than ending on the typo itself.
    """
    return (
        " — and the tweak was fixing your own typo on slide 4, "
        "the one I flagged at 9:04am. Screenshot kept."
    )


def build_line() -> str:
    """Assemble the single line from its scene and twist."""
    line = scene() + twist()
    assert "\n" not in line
    assert len(line) <= 200, f"line is {len(line)} characters, over the 200 gate"
    return line


def main() -> None:
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
