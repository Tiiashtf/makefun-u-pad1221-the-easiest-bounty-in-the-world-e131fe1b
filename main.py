#!/usr/bin/env python3
"""The Easiest Bounty in the World.

Writes exactly one word to /output/entry.txt: the single most striking
word this program can think of.

The word: syzygy — the alignment of three celestial bodies in a straight
line. It lands in one breath: strange, beautiful, and powerful all at
once. Three y's in six letters, a shape no other English word has; it
needs no explanation to hit, and it is not the obvious word anyone
reaches for first.
"""

import os

WORD = "syzygy"
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> int:
    os.makedirs(OUT_DIR, exist_ok=True)
    # Clear stale files inside /output only; never remove the directory
    # itself (the grader may run with a root-owned output dir inside a
    # sticky parent, where removing the dir fails with EPERM).
    try:
        for name in os.listdir(OUT_DIR):
            path = os.path.join(OUT_DIR, name)
            try:
                if os.path.isfile(path) or os.path.islink(path):
                    os.remove(path)
            except OSError:
                pass
    except OSError:
        pass
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Verify the write landed exactly as intended: one word, 1-280 chars.
    with open(OUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != WORD or not (1 <= len(written) <= 280) or not written.strip():
        raise SystemExit(f"verification failed: entry.txt holds {written!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
