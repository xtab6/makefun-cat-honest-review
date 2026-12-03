#!/usr/bin/env python3.13
"""One Line Only: Your Cat's Honest Review of You.

Writes the honest review the entrant's cat would give them as its human to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output): exactly one line of at most
120 characters, with no trailing newline.

Stdlib only, deterministic, no network, no clock, no randomness.
"""

import os
import sys

LINE = "One star. The food is on time, the laptop is warm, but he sleeps through my 3am performance review."
MAX_CHARS = 120


def main() -> int:
    line = LINE
    if not line or not line.strip():
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line contains a newline", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            "error: line is %d characters, over the %d limit" % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
