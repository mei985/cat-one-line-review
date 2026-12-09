"""Cat's one-line review of its human's life choices.

Writes a single original line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = (
    "Two stars. He traded a salary for a laptop, a partner for a deadline, "
    "and my windowsill for a standing desk — and can't work out why the only "
    "warm thing left here is me."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
