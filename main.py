"""A bus mistakes a wave for applause, variant two."""

import os

ENTRY = (
    "I heard nobody pull my cord and my timetable said I was already "
    "four minutes late, so when you waved I assumed you were applauding "
    "my speed and proudly sailed past like a parade float with brakes."
)


def main():
    assert 1 <= len(ENTRY) < 280
    assert ENTRY.endswith(".")
    assert sum(ENTRY.count(mark) for mark in ".!?") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
