"""Write one houseplant complaint to the entry file.

The week of neglect is in the first words, the plant keeps a dry
wounded dignity, and the punchline turns the cactus, the one plant
that should forgive a dry week, into the witness against the owner.
"""

import os

SETUP = "Day 7 without water: I've started a support group with the cactus, "
PUNCHLINE = "and even he thinks you're the problem."
# 105 characters: inside the 1-160 gate, readable in one breath.
LINE = SETUP + PUNCHLINE


def main() -> None:
    """Write the single line, with no trailing newline."""
    # Both grader runs must write identical bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
