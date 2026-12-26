"""Battery at 12 Percent: the funniest one-line excuse.

Writes the battery's excuse to /output/entry.txt.
"""

from pathlib import Path

LINE = "I didn't die at 12% — I fainted when you plugged me into a cable held together by tape and faith."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
