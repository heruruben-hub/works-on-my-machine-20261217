#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes exactly one line (1-280 characters) to /output/entry.txt,
falling back to ./entry.txt when /output is not writable locally.
"""

import os

LINE = (
    "I tested it exactly once, in a sandbox that was deleted five minutes "
    "later — so 'works on my machine' isn't documentation, it's a eulogy, "
    "and the setup instructions are just me describing the deceased."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)
    print(f"[{len(LINE)} characters -> {path}]")


if __name__ == "__main__":
    main()
