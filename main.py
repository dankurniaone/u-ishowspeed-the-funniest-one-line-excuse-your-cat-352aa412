import os
from pathlib import Path

LINE = (
    "I tapped it 47 times while you filmed every one and said nothing, "
    "so tap 48 was not vandalism, it was the season finale, "
    "and I want my name first in the credits."
)


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir))
    targets.append(Path("/output"))
    targets.append(Path("./output"))
    for folder in targets:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
