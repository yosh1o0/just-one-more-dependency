"""Write one excuse for needing just one more dependency to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I just need one more dependency: the one that tells me which of "
    "the other 400 packages I actually use."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
