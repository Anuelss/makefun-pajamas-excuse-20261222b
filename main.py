"""Write one funny excuse for wearing pajamas all day.

The harness expects exactly one line of text in /output/entry.txt.
Only the Python standard library is used.
"""

import os

ENTRY_LINE = (
    "My pajamas have pockets, a forgiving waistband, and zero judgment, "
    "which makes them more qualified than most of my pants."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")

    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()

    lines = written.splitlines()
    assert len(lines) == 1, "entry.txt must contain exactly one line"
    assert lines[0] == ENTRY_LINE, "the written line must match the entry"
    assert lines[0].strip() == lines[0], "no leading or trailing spaces"
    assert "\n" not in lines[0] and "\r" not in lines[0], "single line only"
    assert 1 <= len(lines[0]) <= 200, "the line must be 1 to 200 characters"
    print(lines[0])
    print("characters:", len(lines[0]))


if __name__ == "__main__":
    main()
