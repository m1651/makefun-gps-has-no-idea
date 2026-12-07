#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — entry program.

Writes exactly one joke line, spoken in the voice of a GPS unit to a
driver who is completely lost, to /output/entry.txt.

The joke: the unit stays in its calm, chirpy navigation register and
delivers the turn instruction with total confidence — while admitting,
in the same breath, that it has no idea what is left either.
"""

import os
from pathlib import Path

JOKE = (
    "In 200 feet, turn left. I don't know what's left either, "
    "but I have never said anything with more confidence."
)


def main() -> None:
    # The gate the sealed scorer enforces: 1 to 200 characters, not
    # only white space. Refuse to write a line that would fail it.
    text = JOKE.strip()
    assert 1 <= len(text) <= 200 and text, "joke line fails the gate"
    output_root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_root.mkdir(parents=True, exist_ok=True)
    entry_path = output_root / "entry.txt"
    entry_path.write_text(text + "\n", encoding="utf-8")
    print(entry_path)


if __name__ == "__main__":
    main()
