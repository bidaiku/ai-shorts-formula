"""Best AI Shorts Formula entry: lock, hook, caption, loop."""

from pathlib import Path

FORMULA = (
    "Lock one face and room, hook with the result in second one, "
    "caption every spoken word, and end on the opening frame so "
    "the loop feels endless."
)
OUTPUT_PATH = Path("/output/entry.txt")


def save_entry(text: str) -> None:
    """Write the entry where the grader reads it, when writable."""
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(text, encoding="utf-8")
    except OSError:
        # Printing below still delivers the line on read-only runs.
        pass


def main() -> None:
    # One locked identity, an instant result hook, full captions,
    # and a seamless loop back to frame one: that is the formula.
    # Each beat earns the next second of watch time.
    save_entry(FORMULA)
    print(FORMULA)


if __name__ == "__main__":
    main()
