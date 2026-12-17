"""Reusable cold-email subject formula with a filled example."""
import os
from pathlib import Path

TEXT = (
    "Formula: [Name], quick idea to cut [pain] by [number] without "
    "[feared cost]? Example: Maya, quick idea to cut returns 18% "
    "without hiring support?"
)
WORD_LIMIT = 39  # formula plus example, under forty words


def write_entry() -> str:
    assert len(TEXT.split()) <= WORD_LIMIT
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    return TEXT


if __name__ == "__main__":
    print(write_entry())
