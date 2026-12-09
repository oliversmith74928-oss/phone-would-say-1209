"""make.fun bounty entry: The Funniest Thing Your Phone Would Say.

Writes a single line -- the funniest thing a phone would say if it
could talk -- to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python standard library only.
"""

import os

ENTRY = "I've been at 1% for three hours now \u2014 I'm not dying, I'm just dramatic, and you still haven't plugged me in."


def main():
    # The gate requires 1-200 characters of non-whitespace text.
    assert 1 <= len(ENTRY.strip()) <= 200, "entry out of gate range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
