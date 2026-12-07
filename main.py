"""Chaos forecast entry: write one 2027 crisis forecast line to entry.txt."""

import os

FORECAST = (
    "March 2027: laid off on Friday, bank frozen on Monday, and by "
    "payday the queue for $18 bread reaches the pawn shop."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(FORECAST)


if __name__ == "__main__":
    main()
