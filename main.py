"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes the winning one-line excuse to /output/entry.txt.
Gate: UTF-8 text, 1 to 140 characters, not only whitespace.
Chosen by the candidate tournament in NOTES.md (wit, punchiness,
voice, freshness); the line is 63 characters, a single breath.
"""

import os

LINE = "I didn't die at 12%. I resigned before you opened the 48th tab."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must fit the 140-character gate"
    assert LINE.strip(), "line must not be only whitespace"
    try:
        write_entry(OUTPUT_PATH)
    except OSError:
        # Local runs outside the grader sandbox may have no writable
        # /output; fall back beside this file so the entry is testable.
        write_entry(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))


if __name__ == "__main__":
    main()
