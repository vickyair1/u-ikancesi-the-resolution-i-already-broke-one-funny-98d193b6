"""Write the broken-resolution one-liner to the entry file."""

import os
import sys

LINE = (
    "I resolved to stop swearing, then stepped barefoot on a Lego "
    "in the dark and invented three words my kids now use at school."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must fit the 160-character gate"
    target = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
