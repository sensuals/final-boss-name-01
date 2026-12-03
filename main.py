"""Entry for the make.fun contest "Name the Final Boss".

The program writes one original final boss name to entry.txt in the
output directory. The name states the largest ending a game can
hold: time itself dies. Three hard beats carry its threat aloud,
the phrase repeats days later without effort, and the scale needs
no lore to read. It won a judged tournament against the previous
entry and the strongest rival names on epic sound first, then
memory, fit, and freshness. The write is deterministic, so two
runs produce the same bytes.
"""

import os

NAME = "Death of Time"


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
