#!/usr/bin/env python3
"""Nothing Left to Scream For.

Writes one line to ``entry.txt`` in the output directory: a formal
resignation letter from a house cat quitting its job of living with its
human. The line is 24 words, within the 25-word limit, and the file is
well under the 200-character gate.

The joke turns on a friction every cat owner knows: the cat screams at a
closed door for an hour, the human finally opens it, and the cat walks
away. Played straight in a formal register, the resignation follows from
the discovery that the wanting was the whole position -- with the door
open, there is nothing left to scream for.
"""

import os
import shutil

LINE = (
    "Dear Human, I resign: you finally opened the door I screamed at "
    "for an hour, and now there is nothing left to scream for."
)


def output_dir() -> str:
    """Return the directory the grader expects the entry in."""
    return os.environ.get("OUTPUT_DIR", "/output")


def clean_contents(directory: str) -> None:
    """Remove the contents of ``directory`` but never the directory itself.

    The grader mounts ``/output`` as a volume, so removing the directory
    itself would fail; only its children are cleared.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main() -> None:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    clean_contents(directory)
    words = LINE.split()
    assert len(words) <= 25, "resignation letter exceeds 25 words"
    assert 1 <= len(LINE) <= 200, "entry must be 1 to 200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
