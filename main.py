#!/usr/bin/env python3
"""Write the pajamas excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I took the trash out in them at 7:05, three neighbors in theirs "
    "nodded back, and changing now would be crossing our picket line."
)


def candidate_dirs() -> list[Path]:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return [Path(configured).expanduser()]
    return [Path("/output"), Path.cwd() / "output"]


def write_entry() -> Path:
    last_error: OSError | None = None
    for target in candidate_dirs():
        try:
            target.mkdir(parents=True, exist_ok=True)
            path = target / "entry.txt"
            path.write_text(LINE + "\n", encoding="utf-8")
            return path
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt to any output directory") from last_error


def main() -> None:
    if LINE != LINE.strip() or not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be 1 to 200 characters with no outer spaces")
    if any(mark in LINE for mark in ("\n", "\r")):
        raise ValueError("entry must be exactly one line")
    write_entry()


if __name__ == "__main__":
    main()
