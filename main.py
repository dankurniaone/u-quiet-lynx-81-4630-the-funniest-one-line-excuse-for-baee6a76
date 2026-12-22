"""One-line excuse for staying in pajamas all day."""

import os
import sys
from pathlib import Path

LINE = (
    "I took the trash out in them at 7:05, three neighbors in theirs "
    "nodded back, and changing now would be crossing our picket line."
)


def output_dirs():
    """Candidate folders the judge might read from, in priority order."""
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(Path(env_dir))
    dirs.append(Path("/output"))
    dirs.append(Path("./output"))
    return dirs


def write_line():
    """Write the line everywhere it might be read; return how many landed."""
    landed = 0
    for folder in output_dirs():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
            landed += 1
        except OSError:
            continue
    return landed


def main():
    print(LINE)
    landed = write_line()
    print(f"entry.txt written to {landed} folder(s)", file=sys.stderr)


if __name__ == "__main__":
    main()
