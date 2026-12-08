"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin pitch to $MAKEFUN_OUTPUT_DIR/entry.txt
(falls back to ./output/entry.txt when the variable is unset).
Stdlib only.
"""

import os

LINE = (
    "TOASTER ($BRN): the first coin you mine by burning toast \u2014 "
    "12,000 slices torched so far, and the whitepaper calls the smoke "
    "a deflationary event."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
