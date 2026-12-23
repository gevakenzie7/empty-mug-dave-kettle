"""Empty mug at 3 PM: a refill ultimatum with Dave holding the kettle."""

import os

ENTRY = (
    "3:00 PM. Empty since 9:12. Dave is holding the kettle and smiling. "
    "Refill me by 3:05, or I go home with Dave."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must fit the 160-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
