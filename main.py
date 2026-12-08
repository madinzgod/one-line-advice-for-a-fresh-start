#!/usr/bin/env python3
"""Entry for make.fun's "One Line, Anyone: Advice for a Fresh Start" bounty.

Writes one line to /output/entry.txt: a single sentence of advice for
someone beginning again, written to be acted on the same day it is read.
"""

import os

LINE = (
    "Forgive yourself for yesterday before breakfast, then do one "
    "small thing your future self will thank you for."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
