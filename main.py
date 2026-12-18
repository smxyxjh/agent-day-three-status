"""One-line entry: an agent's day-three status update."""

from pathlib import Path

MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")
LINE = (
    "Day three update: the five-minute task is 94% done, and the "
    "last 6% has scheduled a meeting to discuss why it needs a "
    "roadmap."
)


def check(text: str) -> str:
    """Return the entry only if it fits the one-line gate."""
    assert text == text.strip(), "entry must not have surrounding space"
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    return text


def main() -> None:
    entry = check(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
