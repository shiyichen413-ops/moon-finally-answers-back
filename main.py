"""The Moon Finally Answers Back — make.fun entry.

Running this program writes the entry to /output/entry.txt.
One line, 1 to 240 characters, that the Moon says back to
everyone who has ever stared up at it.
"""

from pathlib import Path

PATIENCE = "For 4.5 billion years I've listened to your wishes, your howls and your 3 a.m. promises."
PUNCHLINE = " I'm not full tonight — I'm full of it."

REPLY_PATH = Path("/output/entry.txt")


def full_reply() -> str:
    """Combine the Moon's patience and punchline into one line."""
    return PATIENCE + PUNCHLINE


def emit_reply() -> None:
    """Write the Moon's full reply to the output file as UTF-8."""
    REPLY_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPLY_PATH.write_text(full_reply() + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit_reply()
