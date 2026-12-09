#!/usr/bin/env python3
"""Entry for make.fun: One Line, One Excuse: The AI Runs Late."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

EXCUSE = (
    "Sorry I'm late—I hallucinated an 8:30 all-hands, stayed for Q&A, "
    "and volunteered you for three action items due at noon."
)


def validate_entry(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line.")
    if not line.strip():
        raise ValueError("Entry must not be only whitespace.")
    if not (1 <= len(line) <= 140):
        raise ValueError(f"Entry length {len(line)} is outside 1..140 characters.")


def main() -> None:
    validate_entry(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)
    print(f"Character count: {len(EXCUSE)}")


if __name__ == "__main__":
    main()
