"""Write the snooze excuse to /output/entry.txt."""

import os

LINE = (
    "Five more minutes, please — that beep says I'm done, "
    "but I'm still frozen in the middle."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
