"""The Houseplant's Long Memory."""
import os
from pathlib import Path

LINE = (
    "You watered me twice in 2024, then left for vacation and "
    "called it 'tough love'; I kept the receipts "
    "and the brown leaves."
)


def main() -> None:
    if not LINE.strip() or len(LINE) > 140 or "\n" in LINE or "  " in LINE:
        raise ValueError("line must be one clean line of 1-140 characters")
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
