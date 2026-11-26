"""The Moon Finally Answers Back — make.fun entry.

Running this program writes the entry to /output/entry.txt.
One line, 1 to 240 characters, that the Moon says back to
everyone who has ever stared up at it.
"""

from pathlib import Path

LISTENED = (
    "For 4.5 billion years I've listened to your wishes, your howls "
    "and your 3 a.m. promises. "
)
ANSWER = "I'm not full tonight — I'm full of it."

OUT_FILE = Path("/output/entry.txt")


def moon_reply() -> str:
    """Join the Moon's patience and its punchline into one line."""
    return LISTENED + ANSWER


def write_reply() -> None:
    """Write the Moon's line to the output file as UTF-8."""
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(moon_reply() + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_reply()
