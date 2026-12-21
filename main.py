"""What the Fridge Grumbles at 2 AM — one-line entry.

Writes the fridge's complaint to /output/entry.txt as required by the
competition gate (UTF-8 text, 1 to 139 characters, not only white space).
"""

import os

# Inventory beats, in the order the fridge recites them at 2 a.m.:
# the survivor, the suspect, the keepsake it refuses to throw out,
# and finally the intruder caught in its own light.
BEATS = (
    "2 a.m. audit: one lone brave pickle",
    "soup with a past",
    "your ex's hot sauce I still won't bury",
    # Echo the "still" from the keepsake beat: neither of them has moved on,
    # and the fridge knows the browsing story is a lie.
    "and you, still calling this browsing",
)

LINE = "; ".join(BEATS) + "."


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
