"""One-sentence entry: a bus explains why it drove past the stop."""

import os

ENTRY = 'I heard nobody pull my cord and my timetable said I was already four minutes late, so when you waved I assumed you were applauding my speed and proudly sailed past like a parade float with brakes.'


def main() -> None:
    assert 1 <= len(ENTRY) < 280, len(ENTRY)
    assert ENTRY.endswith(".")
    assert sum(ENTRY.count(mark) for mark in ".!?") == 1, "exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
