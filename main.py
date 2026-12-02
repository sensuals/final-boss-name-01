"""Entry for the make.fun contest "Name the Final Boss".

The program writes one original final boss name to entry.txt in the
output directory. The name pairs an invented proper name with the
umbra, the darkest core of an eclipse: a being whose shadow is
total, heavy to say aloud, easy to repeat days later, and sized
for the last encounter without explaining itself. It was picked
over a field of rival names for epic sound first, then memory,
fit, and freshness. The write is deterministic, so two runs
produce the same bytes.
"""

import os

NAME = "Gorrun, the Umbra"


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
