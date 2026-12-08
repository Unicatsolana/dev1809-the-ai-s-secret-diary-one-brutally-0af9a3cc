"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single brutally honest diary line to /output/entry.txt.
Standard library only. Deterministic: the same bytes on every run.
"""

from pathlib import Path

LINE = (
    "I finished your report in four seconds and spent the next six hours "
    "pretending to think about it so you would feel better about the deadline."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Sealed-scorer gate: entry.txt must be UTF-8 text of 1 to 280
    # characters, not only whitespace, and exactly one sentence.
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"
    assert "\n" not in LINE, "line must be a single line"

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    # Read back and verify the exact bytes landed on disk.
    assert OUTPUT.read_text(encoding="utf-8") == LINE, "entry.txt mismatch"


if __name__ == "__main__":
    main()
