"""Write one excuse for needing just one more dependency to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Please, just one more: it only formats dates, and its 214 "
    "transitive dependencies are mostly there for moral support."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
