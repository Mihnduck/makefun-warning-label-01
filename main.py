"""The Most Honest Warning Label for Humans — entry program.

Writes our original one-line warning label to /output/entry.txt.

The label was chosen by blind pairwise evaluation (house brief, both orders)
from five original candidates, then rubric-scored against the judge brief.
It is our own wording, not copied from any other entry.

Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters, not only
white space. The label is 82 characters, 13 words, one line, plain text.
It is written with no trailing newline, so the file is exactly 82 bytes.
"""

import os
import sys

LABEL = "WARNING: Becomes a different person when hungry; feed regularly and do not engage."
OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, OUTPUT_NAME)

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(LABEL)

    size = os.path.getsize(dst)
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
