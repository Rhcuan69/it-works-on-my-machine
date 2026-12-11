"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes the one-line excuse to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, falling back to /output for the server sandbox).
"""

import os

LINE = (
    "It works on my machine, which has never met a second user, "
    "a second timezone, or a CFO double-clicking 'Pay' at 9:01 a.m."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
