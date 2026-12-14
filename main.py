"""Steamed-shoe excuse, served as a single line.

The joke lives in one string; everything else here is plumbing that
checks the competition gate and drops the line where the judge reads.
"""
from pathlib import Path

# Gate for this bounty: the excuse may run to two hundred characters.
MAX_CHARS = 200
DESTINATION = Path("/output/entry.txt")

EXCUSE = (
    "Sorry I'm late — my neighbor's toddler hid my left shoe in the rice cooker, "
    "and I only found it when breakfast started smelling like socks."
)


def checked_excuse() -> str:
    """Hand back the excuse, but only while it still fits the gate."""
    length = len(EXCUSE)
    if length > MAX_CHARS:
        raise ValueError(f"excuse runs {length} chars; gate allows {MAX_CHARS}")
    if "\n" in EXCUSE:
        raise ValueError("one line means one line: no newline allowed")
    return EXCUSE


def deliver() -> None:
    """Write the excuse to the judge's file and echo it for the log."""
    text = checked_excuse()
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text, encoding="utf-8")
    print(text)


def excuse_length() -> int:
    """Report how much of the gate the steamed shoe actually uses."""
    return len(checked_excuse())


if __name__ == "__main__":
    deliver()
