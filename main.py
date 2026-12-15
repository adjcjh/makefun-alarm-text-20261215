#!/usr/bin/env python3
"""Write one 5 A.M. alarm-clock text to /output/entry.txt."""

from pathlib import Path

LINE = "Wake up. Your dreams filed a noise complaint, so I am legally required to be this annoying."
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the contest rules."""
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.endswith(".") or line.endswith(".."):
        raise ValueError("entry must end with a single period")
    return line


def main() -> None:
    entry = validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    print(f"{entry} ({len(entry)} characters)")


if __name__ == "__main__":
    main()
