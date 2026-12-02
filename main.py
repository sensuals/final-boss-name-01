"""Entry for the make.fun contest "Name the Final Boss".

The program writes one original final boss name to entry.txt in the
output directory. The name is a single invented word chosen to land
hard when spoken aloud: a lament sung at the last door of the game,
short enough to repeat days later and heavy enough to threaten.
The write is deterministic, so two runs produce the same bytes.
"""

import os

NAME = "THRENODY"


def output_path() -> str:
    """Return the entry.txt path inside the harness output folder."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main() -> None:
    """Write the boss name as UTF-8 text with no extra bytes."""
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(NAME)


if __name__ == "__main__":
    main()
