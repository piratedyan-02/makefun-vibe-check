#!/usr/bin/env python3
"""Write one vibe-check line to /output/entry.txt.

Entry for the make.fun bounty "Vibe Check"
($2, https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one line, 1 to 199 characters,
naming the vibe the entrant's own codebase gives off — one sentence,
funny and specific, no padding. The codebase here is the make.fun
bounty-entry pipeline itself: dozens of tiny repos, each a single
one-liner or mini-program chasing a $2 prize. The line names that
exactly — deadline panic, cheap USDC dreams, forty tiny repos each
convinced it is the one that finally pays the rent.
"""

import os
from pathlib import Path

LINE = (
    "My codebase smells of deadline panic and cheap USDC dreams "
    "\u2014 forty tiny repos, each one absolutely certain it\u2019s "
    "the entry that finally pays the rent."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
