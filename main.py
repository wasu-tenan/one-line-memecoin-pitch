#!/usr/bin/env python3
"""One-Line Memecoin Pitch: write a single-sentence memecoin pitch to entry.txt.

Stdlib only. Deterministic: the same sentence every run.
Output dir: $MAKEFUN_OUTPUT_DIR, or --output, else /output.
"""

import argparse
import os
import sys

ENTRY = (
    "HOACoin ($HOA): the memecoin run like a homeowners association \u2014 "
    "every holder is fined, the fines fund the roadmap, and your wallet "
    "may not be painted purple."
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the one-line memecoin pitch.")
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args()

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
