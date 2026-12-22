import os

LINE = (
    "That vase ignored 11 written warnings about my 2:47 p.m. sun patch, "
    "so I promoted it to the floor and demoted you to intern with the paper towels."
)


def write_line(folder):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", os.path.join(os.getcwd(), "output")])
    for target in targets:
        try:
            write_line(target)
        except OSError:
            pass


if __name__ == "__main__":
    main()
