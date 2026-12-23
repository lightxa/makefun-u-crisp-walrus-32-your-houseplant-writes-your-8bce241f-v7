#!/usr/bin/env python3
"""Write the one-line houseplant performance review entry."""

from pathlib import Path

ENTRY = (
    "Final appraisal: Watering was sporadic, light was theoretical, and your "
    "three-week absence was logged as 'just popping out.' Two leaves resigned "
    "this year. Rating: lucky, not competent; PIP attached."
)


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be exactly one line.")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"Entry must be 1 to 200 characters, got {len(entry)}.")


def main() -> None:
    validate(ENTRY)

    output_path = Path(__file__).resolve().parent / "output" / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")

    root_output = Path("/output/entry.txt")
    try:
        root_output.parent.mkdir(parents=True, exist_ok=True)
        root_output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass

    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
