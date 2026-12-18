#!/usr/bin/env python3
"""Write the one-line entry for One Line: The Fridge at Midnight.

The line is built as setup, contradiction, punchline: the midnight fridge
opens, its owner declares there is nothing to eat, then eats anyway, and the
absurd final comparison lands last. It is a single sentence, 131 characters,
well inside the 280-character gate, and the program is deterministic: every
run writes exactly the same bytes.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "At midnight I open the fridge, declare there is nothing to eat, "
    "then eat cheese standing in its light like a raccoon who pays rent."
)


def main() -> None:
    output = Path(
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
