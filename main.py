"""The funniest one-line excuse for being late: a mirror standoff."""

import os
import re

LINE = (
    "Sorry I'm late \u2014 my reflection refused to leave the mirror "
    "until I admitted it was better-looking than me."
)


def validate(line: str) -> None:
    assert 1 <= len(line) <= 160, f"character count {len(line)} outside 1..160"
    assert line.strip(), "line must not be blank"
    assert "\n" not in line, "must be one line"
    # Single sentence: only the final full stop may terminate it.
    assert not re.search(r"[.!?]", line[:-1]), "must be a single sentence"
    assert line.endswith("."), "must close the sentence"


def main() -> None:
    validate(LINE)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
