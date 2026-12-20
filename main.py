"""Write the houseplant's one line to the output entry file."""

import os
from pathlib import Path

TIMELINE = "April: last drink. May: plastic fern, my window. June: I quit."
PUNCH = "You dust me before guests so the corpse looks loved."
LINE = f"{TIMELINE} {PUNCH}"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
