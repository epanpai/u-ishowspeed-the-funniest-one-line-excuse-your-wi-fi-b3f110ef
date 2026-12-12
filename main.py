#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes one line (at most 200 characters) to /output/entry.txt:
the router's own excuse for dropping the connection, with concrete
router detail and the twist landing on the last words.

Standard library only. No network, no secrets, deterministic:
every run writes byte-identical output.
"""

import os
import sys

# The entry: one line, 167 characters. It stacks three concrete
# router-specific pressures -- 43 devices hanging off the antennas,
# the neighbour's microwave screaming on the same channel, and the
# blinking red light every user has stared at -- then reframes that
# red light as a tiny white flag: the router did not fail, it
# surrendered. The apology up front and the surrender at the end
# keep it in the router's own voice and quotable out loud.
ENTRY = (
    "Sorry, I surrendered: 43 devices hanging off my antennas, "
    "the neighbour's microwave screaming on my channel, and my "
    "blinking red light was me waving a tiny white flag."
)


def main() -> int:
    # Gate, mirroring the sealed scorer: UTF-8 text, 1-200 characters,
    # not only whitespace, a single line.
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > 200:
        print(f"entry is {len(text)} characters, over the 200 limit",
              file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable as UTF-8

    # An empty MAKEFUN_OUTPUT_DIR means unset: fall back to /output,
    # the path the grader reads.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Verify what was written, byte for byte.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != (text + "\n").encode("utf-8"):
        print("verification failed: entry.txt does not match", file=sys.stderr)
        return 1
    print(f"wrote {out_path}: {len(text)} characters")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
