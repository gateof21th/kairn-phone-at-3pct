"""Last words from a phone at 3% battery."""

import os

# Not a generic goodbye: the phone finally enforces the rule its
# owner set for someone else and exempted themselves from.
LINE = (
    "I'm not dying at 3% — I'm finally enforcing the screen-time limit "
    "you set for your kid and never once obeyed yourself."
)
LIMIT = 140


def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    assert "\n" not in LINE, "must be exactly one line"
    assert LINE.count(".") == 1 and LINE.endswith("."), "one sentence only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "output.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
