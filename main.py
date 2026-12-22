import os

LINE = "My daughter declared Pajama Day at 7:30, fined my jeans ten stickers, and still patrols the hall at 6 to catch me changing."


def candidate_paths():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    paths = []
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.extend(["/output/entry.txt", os.path.join(".", "output", "entry.txt")])
    # Deduplicate while preserving order, in case env points at a default.
    seen = set()
    unique = []
    for path in paths:
        key = os.path.normpath(path)
        if key not in seen:
            seen.add(key)
            unique.append(path)
    return unique


def write_entry(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    for path in candidate_paths():
        try:
            write_entry(path)
        except Exception:
            continue


if __name__ == "__main__":
    main()
