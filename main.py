#!/usr/bin/env python3
"""Write one funny excuse, in the phone's own voice, to entry.txt.

The competition gate accepts UTF-8 text of 1 to 140 characters.
This program uses only the standard library and no network.
"""

import os

LINE = (
    "I'm at 1% because you used my flashlight—for the third time "
    "tonight—to find the charger already plugged into me."
)


def check_line(line: str) -> None:
    """Enforce the published gate before anything is written."""
    if not 1 <= len(line) <= 140:
        raise ValueError("line outside the 1-140 character gate")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-blank line")


def main() -> None:
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
