"""One-liner Laughs entry: writes a single funny line to entry.txt."""

import os

LINE = (
    "I set Do Not Disturb for 1 hour and checked my phone "
    "40 times to supervise the silence."
)


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
