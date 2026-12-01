#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes one line: the funniest last words a phone could say as its
battery hits 1%. The line is fixed in this file so the program is fully
deterministic: the same bytes every run, on any machine.

The chosen line was picked by strict-judging 10 candidates against the
judge brief in order (phone's own last words at 1% > real laugh >
fresh angle > true phone detail > tight). It wins because the phone
spends its final percent on a petty act of revenge — sending the
unsent text to the owner's ex — instead of begging the charger or
promising to be good. One concrete scene, a real phone detail (the
unsent draft), an escalating double punchline ("I'm sending it" then
"Goodbye"), and nothing explained.

Stdlib only. Writes exactly the line (no trailing newline) to
/output/entry.txt by default; an optional first argument or the
OUTPUT_PATH environment variable may point at a different entry file.
"""

import os
import sys

LINE = (
    "I'm at 1% and the only thing I have left is the unsent text "
    "to your ex. I'm sending it. Goodbye."
)


def main() -> int:
    # Gate: the entry must be UTF-8 text of 1-200 characters,
    # not only whitespace.
    assert 1 <= len(LINE) <= 200, "entry line out of gate range"
    assert LINE.strip(), "entry line must not be only whitespace"
    LINE.encode("utf-8")

    out_path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "OUTPUT_PATH", "/output/entry.txt"
    )

    # Create the output directory if needed, but never delete it:
    # only its contents are ever overwritten (this file alone).
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Robustness: read the file back and verify the exact bytes landed,
    # so a partial write or encoding slip can never pass silently.
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == LINE.encode("utf-8"), "entry.txt bytes mismatch"
    assert len(written) == len(LINE), "entry.txt length mismatch"

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
