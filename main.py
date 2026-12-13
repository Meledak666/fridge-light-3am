"""Fridge Light 3 A.M. — one line, four required elements:
concrete leftover, mumbled excuse, breakfast scapegoat, final turn.
"""

import os

LINE = (
    "Fried chicken at 3 a.m., bones lined up like a fence: "
    "'just checking it was good.' Tomorrow the raccoon is blamed. "
    "There is no raccoon. There is a husband."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
