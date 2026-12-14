"""The Funniest Excuse for Oversleeping: one line, deterministic.

Python standard library only, no network, no API keys. The joke:
a five-minute snooze negotiated like a treaty, ratified by the
body for four hours. Writes the line (at most 120 characters)
to /output/entry.txt.
"""

import os

LINE = (
    "My alarm went off, I negotiated a five-minute extension, "
    "and my body ratified it as a four-hour treaty."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE, "entry must stay one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
