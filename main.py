#!/usr/bin/env python3
"""One-line excuse for being late, for the make.fun bounty.

The line: politeness as an involuntary job. One held door at 8:50
escalates into unpaid staff duty for the next forty people, which is
both the mechanism of the delay and the cost the speaker paid.
"""

import os

LINE = (
    "Sorry — I held the door for one person at 8:50 and somehow "
    "became staff for the next forty."
)


def main() -> None:
    # Sealed gate: UTF-8 text, 1-140 characters, one line.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
