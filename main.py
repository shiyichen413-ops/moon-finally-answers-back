"""The Moon Finally Answers Back — make.fun entry.

Running this program writes the entry to /output/entry.txt.
One line, 1 to 240 characters, that the Moon says back to
everyone who has ever stared up at it.
"""

from pathlib import Path

ENTRY_TEXT = (
    "For 4.5 billion years I've listened to your wishes, your howls "
    "and your 3 a.m. promises. I'm not full tonight — I'm full of it."
)

OUTPUT_PATH = Path("/output/entry.txt")


def record_entry() -> None:
    """Write the Moon's line to the output file as UTF-8."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    record_entry()
