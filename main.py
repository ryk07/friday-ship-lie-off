#!/usr/bin/env python3
"""The Friday Ship Lie-Off — entry program.

Writes a single line (1-140 characters), the most convincing lie a
developer tells themselves right before shipping on a Friday, to
/output/entry.txt, per RULES.txt.
"""

import os

LINE = (
    "It's 4:58 on a Friday, the deploy touches payments, and it worked "
    "once in staging \u2014 ship it, Monday me is braver than Friday me."
)


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"line is {len(line)} characters, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    out_path = os.path.join("/output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Local sanity echo: the gate counts characters, not bytes.
    print(f"wrote {len(line)} characters to {out_path}")


if __name__ == "__main__":
    main()
