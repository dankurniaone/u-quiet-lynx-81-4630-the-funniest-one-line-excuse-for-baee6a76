#!/usr/bin/env python3
"""Pajamas one-liner entry."""

import os
from pathlib import Path

LINE = (
    "I took the trash out in them at 7:05, three neighbors in theirs "
    "nodded back, and changing now would be crossing our picket line."
)


def candidate_dirs():
    ordered = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        ordered.append(Path(env_dir))
    ordered.append(Path("/output"))
    ordered.append(Path("./output"))
    unique = []
    for directory in ordered:
        if directory not in unique:
            unique.append(directory)
    return unique


def main():
    for directory in candidate_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(LINE + "\n", encoding="utf-8")
            return 0
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
