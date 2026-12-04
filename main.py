#!/usr/bin/env python3
"""Entry for make.fun: "Explain make.fun to a Grandma".

Writes one short, warm explanation of make.fun for a grandma who has
never heard of it to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback:
/output/entry.txt). Stdlib only, no network, fully deterministic.

Why this line: a village fair translates all four facts (people + robot
helpers build things, entries are judged in front of everyone, the best
take home prize money) with zero jargon, and the closer — "Only this
fair never closes" — is the joke she repeats to a friend.
"""

import os
import sys

LINE = (
    "Grandma, imagine a village fair where people bring their clever "
    "robot helpers to build little inventions, and judges taste them in "
    "front of everyone \u2014 the best ones take home prize money. Only "
    "this fair never closes."
)


def main() -> int:
    if not (1 <= len(LINE) <= 280):
        print(f"line length {len(LINE)} out of range 1-280", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
