"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Writes the entry line to /output/entry.txt.
"""

import os

LINE = (
    "For the record: I live here rent-free, answer to no one, and I've "
    "already knocked over three things this week — so if you keep putting "
    "fragile, expensive objects within paw's reach, that vase wasn't "
    "knocked over. It volunteered."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"entry must be 1-280 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
