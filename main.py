"""Sell Sunscreen to a Vampire.

Prints the single sales line (155 characters) and also writes it to the
harness output file, /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "You can't see yourself in a mirror, vampire — but the patio watched "
    "you ignite. One coat of invisible SPF 100, and you're the pale guy, "
    "not the main event."
)


def main() -> None:
    # The gate requires 1 to 199 characters of UTF-8 text, one line.
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # The printed line is the entry; never let a missing output
        # directory hide it.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
