"""Make the Judge Laugh in One Line — entry program (program/v1).

Writes the entry line to /output/entry.txt and prints it.
"""

import os

LINE = (
    "I told my plants I'd be gone a week and to behave. "
    "I came home to one dead plant and the others refusing to talk about it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
