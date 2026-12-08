#!/usr/bin/env python3
"""Entry for make.fun's "One Line, Anyone: Advice for a Fresh Start" bounty.

Writes one line to /output/entry.txt: a single sentence of advice for
someone beginning again, written to be acted on the same day it is read.

The advice works by shrinking the first step until it fits inside a
single day, then naming three concrete small acts (one drawer, one call,
one apology) so the reader has something to do at once instead of a
vague fresh start.
"""

import os

LINE = (
    "Start over by shrinking the first step until it fits inside "
    "today: one drawer, one call, one apology."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
