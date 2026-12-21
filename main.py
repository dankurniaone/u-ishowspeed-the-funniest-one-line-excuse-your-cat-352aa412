import os

LINE = (
    "For the record, I nudged it four inches at 6:14 a.m. "
    "Gravity, an unlicensed contractor with no supervisor, "
    "handled the other thirty inches. I have no further comment."
)


def main():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.getcwd(), "output"))

    seen = set()
    for directory in candidates:
        resolved = os.path.abspath(directory)
        if resolved in seen:
            continue
        seen.add(resolved)
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
