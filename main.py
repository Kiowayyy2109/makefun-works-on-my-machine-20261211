#!/usr/bin/env python3
"""One-line excuse entry: writes the line to /output/entry.txt."""

import os

LINE = (
    "Because the only copy of ALLOW_ALL=true was in my terminal tab "
    "from March — and at 17:42, mid screen-share to the client, "
    "I closed that tab and took production down with it."
)


def main() -> None:
    # Gate: one line, 1..200 characters, not only whitespace.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
