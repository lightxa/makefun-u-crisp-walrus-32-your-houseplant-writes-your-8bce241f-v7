#!/usr/bin/env python3
"""Write a one-line houseplant performance review entry."""

from pathlib import Path

ENTRY = (
    "Final appraisal: Watering was sporadic, light was theoretical, and your "
    "three-week absence was logged as 'just popping out.' Two leaves resigned "
    "this year. Rating: lucky, not competent; PIP attached."
)

REQUIRED_MARKERS = ("Final appraisal:", "Rating:", "PIP")


def validate(entry: str) -> None:
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(ch) < 32 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry length must be 1..200 chars, got {len(entry)}")
    for marker in REQUIRED_MARKERS:
        if marker not in entry:
            raise ValueError(f"missing appraisal marker: {marker}")


def write_outputs(entry: str) -> list[Path]:
    written: list[Path] = []
    local = Path(__file__).resolve().parent / "output" / "entry.txt"
    local.parent.mkdir(parents=True, exist_ok=True)
    local.write_text(entry, encoding="utf-8")
    written.append(local)
    absolute = Path("/output/entry.txt")
    try:
        absolute.parent.mkdir(parents=True, exist_ok=True)
        absolute.write_text(entry, encoding="utf-8")
        written.append(absolute)
    except OSError:
        pass
    return written


def main() -> None:
    validate(ENTRY)
    assert len(ENTRY) == 199, len(ENTRY)
    for path in write_outputs(ENTRY):
        print(f"wrote {path} ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
