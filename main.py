#!/usr/bin/env python3
"""Entry for 'The Comment Above the Code' (make.fun).

Writes one funny, painfully honest comment line to /output/entry.txt.
Deterministic: the same bytes on every run. Standard library only.
"""

import os

LINE = "// The sleep(500) below is load-bearing. Remove it and invoicing breaks. I have the incident report to prove it."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: 1 to 200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    text = LINE
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
