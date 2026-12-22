#!/usr/bin/env python3
"""Write the one-line pajamas excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "The same delivery driver saw me in these pajamas at 9:04, 12:30, and 6:37 — "
    "changing now would make him think a stranger broke in."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./output")


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
