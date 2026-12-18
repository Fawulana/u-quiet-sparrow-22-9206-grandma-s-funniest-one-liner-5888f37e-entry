"""Grandma's funniest one-liner: soup, Sunday, and the church group."""

import os

LINE = (
    "I made soup for twelve, so either visit Sunday "
    "or I'm telling the church group you chose hunger over Grandma."
)


def main() -> None:
    # Gate guard: exactly one line, 1-120 UTF-8 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 120
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Fallback for local runs where /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
