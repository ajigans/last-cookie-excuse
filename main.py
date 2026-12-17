"""Last Cookie Excuse: writes one line to /output/entry.txt."""

import os

LINE = "I was saving it from going stale; a hero's work is thankless and crumb-covered."


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 120, "the entry must fit the 120-character cap"
    assert line.endswith("."), "the excuse should land as a complete sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
