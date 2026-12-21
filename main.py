"""What the Fridge Grumbles at 2 AM — one-line entry.

Writes the fridge's complaint to /output/entry.txt as required by the
competition gate (UTF-8 text, 1 to 139 characters, not only white space).
"""

import os

LINE = (
    "2 a.m. inventory: one brave pickle, soup with a past, "
    "your ex's hot sauce I won't bury, and you, pretending this is browsing."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local runs outside the grader sandbox may not be able to write
        # to /output; fall back to a local output directory.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
