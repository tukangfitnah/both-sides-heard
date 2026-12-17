"""The Pillow's Alibi: One Funny Line.

Writes the entry for make.fun's "The Pillow's Alibi: One Funny Line"
bounty to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``.

The pillow defends itself with evidence only it could hold: the owner
wept into it until 2 a.m. over Daniel, missed the 8 a.m. flight, and
blamed the pillow. Flipping a pillow to the cold side is the owner's
usual escape; here both sides were present for the whole night, so
neither side can be used to bury the story.

Deterministic: the line is a constant, so every run writes identical
bytes. Standard library only, no network.
# Intent: the flip is the verdict -- a pillow has two sides and no
# alibi problem, because both of them were awake for Daniel.
"""

import os
import sys

LINE = (
    "You wept into me till 2 a.m. over Daniel, missed your 8 a.m. "
    "flight, and blamed me. Flip me \u2014 both sides heard everything."
)

MAX_CHARS = 160


def main() -> int:
    # Gate rules, checked here before writing: UTF-8 text of 1-160
    # characters, not only white space, and a single line.
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("entry must be one non-blank line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"entry is {len(LINE)} characters, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
