#!/usr/bin/env python3
"""Entry for make.fun 'Funniest CAPTCHA One-Liner'.

Writes a single line — the funniest thing a CAPTCHA challenge could say
to a human trying to prove they are not a robot — to /output/entry.txt.

Standard library only. The line is written with no trailing newline so
the file holds exactly the line and nothing else.
"""

import os

LINE = (
    "Prove you're human: click every square with a traffic light. "
    "I already know which ones you missed. "
    "I just enjoy watching you try again."
)


def main() -> None:
    # Gate: the entry must be a single non-empty line of 1-200 chars.
    if not LINE or len(LINE) > 200:
        raise SystemExit(f"entry line invalid: {len(LINE)} chars (must be 1-200)")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
