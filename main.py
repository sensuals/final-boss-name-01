"""Entry for the make.fun contest "Name the Final Boss".

The program writes one original final boss name to entry.txt in the
output directory. The name gives the last encounter a named figure
and a sentence it carries out: Kazmor, the Hangman of Heavens. The
hard two-beat name lands when spoken aloud, the gallows image over
the heavens returns days later without effort, and the scale needs
no lore to read. It won a judged tournament against the previous
entry and the strongest rival names on epic sound first, then
memory, fit, and freshness. The write is deterministic, so two
runs produce the same bytes.
"""

import os

NAME = "Kazmor, the Hangman of Heavens"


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
