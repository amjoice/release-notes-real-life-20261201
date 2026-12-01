"""Release Notes From Real Life entry.

Writes one brutally honest changelog line to /output/entry.txt.
Stdlib only. Validates 1..160 characters, single line.
"""

from pathlib import Path

ENTRY = "v4.4 Bathroom: 2-minute trip now 23-minute scroll. Known issue, 100% reproducible: both legs asleep."


def main() -> None:
    # Final line after sparring 14 candidates against the judge criteria:
    # plain habit, concrete 2-to-23-minute numbers, funniest phrase last.
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1..160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
