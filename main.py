#!/usr/bin/env python3
"""One honest line from a wallet, the day after payday."""

import os
from pathlib import Path

# The wallet speaks for itself: rent and the January-only gym took the
# serious money, the celebratory sushi took the rest, and what remains
# is small change plus documentary evidence.
LINE = (
    "Yesterday I was fat with a whole paycheck; today rent, a gym I "
    "only visit in January, and celebratory sushi have left me "
    "guarding $11.42 and the receipt."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
