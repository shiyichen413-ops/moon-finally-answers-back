"""The Moon Finally Answers Back — make.fun entry.

Running this program writes the entry to /output/entry.txt.
One line, 1 to 240 characters, that the Moon says back to
everyone who has ever stared up at it.
"""

from pathlib import Path

REPLY = "For 4.5 billion years I've listened to your wishes, your howls and your 3 a.m. promises. I'm not full tonight — I'm full of it."

ENTRY_FILE = Path("/output/entry.txt")


def the_moons_answer() -> str:
    """Return the Moon's single line, word for word."""
    return REPLY


def persist() -> None:
    """Write the Moon's answer to the output file as UTF-8."""
    ENTRY_FILE.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(the_moons_answer() + "\n", encoding="utf-8")


if __name__ == "__main__":
    persist()
