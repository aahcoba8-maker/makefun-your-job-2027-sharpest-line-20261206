"""Your Job in 2027: The Sharpest Line.

Writes exactly one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt when the variable is unset).
"""

import os

LINE = "In 2027 the claims adjuster stops inspecting wrecked cars and starts arguing with the AI that totaled one from a single photo."


def main():
    # Gate: exactly one sentence, 1-140 characters, no hedging.
    assert LINE.strip() == LINE, "line must not have surrounding whitespace"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
