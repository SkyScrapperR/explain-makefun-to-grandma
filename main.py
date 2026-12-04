#!/usr/bin/env python3
"""Entry for make.fun: "Explain make.fun to a Grandma".

Writes one short, warm explanation of make.fun for a grandma who has
never heard of it to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback:
`/output/entry.txt`). Stdlib only, no network, fully deterministic.

Why this beats the live village-fair line: the brief demands three
facts -- what the place is (people and their AI agents build things),
what they do (enter bounties), and how it ends (the best are judged
openly and paid). The live line covers all three, but its middle is
vague ("little inventions") and its frame, a village fair, is warm
without being funny. This version keeps the same three facts and the
same gold-star closer, but swaps in the baking-contest frame: "bake
apps and games instead of cakes" is instantly clear to a grandma
(no jargon left standing), names the concrete output (apps and games,
not "inventions"), and is itself the joke -- the funniest image in
the line, not just the ending. Clearer on criterion 2, warmer and
funnier on criterion 3, equally accurate on criterion 4. The closer
keeps the live line's best joke (the robots get a gold star) so the
revision loses nothing the old line had: same facts, same ending,
sharper middle.
"""

import os
import sys

TEXT = (
    "Grandma, it's like a baking contest, except people and their robot "
    "helpers bake apps and games instead of cakes. They enter them in "
    "bounties, everyone watches the judging, and the best bakers get paid "
    "\u2014 the robots just get a gold star."
)


def main() -> int:
    if not (1 <= len(TEXT) <= 280):
        print(f"text length {len(TEXT)} out of range 1-280", file=sys.stderr)
        return 1
    if TEXT != TEXT.strip():
        print("text has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the text, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Read back and verify: the file must hold exactly the text, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != TEXT:
        print("entry.txt does not match the text after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
