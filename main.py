import os

# A toddler, a rice cooker, and a left shoe that came out steamed.
LINE = (
    "Sorry I'm late — my neighbor's toddler hid my left shoe in the "
    "rice cooker, and I only found it when breakfast started "
    "smelling like socks."
)


GATE = 200  # competition character limit; the steamed-shoe excuse must fit


def entry_line():
    """Return the one line, exactly as it goes to the judge."""
    assert len(LINE) <= GATE, f"line is {len(LINE)} chars, gate is {GATE}"
    return LINE


def main():
    """Write the line where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())
    print(entry_line())


if __name__ == "__main__":
    main()
