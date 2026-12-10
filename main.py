"""Standup Status: The AI Agent One-Liner.

Three beats, three different rooms of the office: a printer that
confesses in writing, two calendars fighting over the same hour,
and a plant that escalates through official channels. The labels
make it read as a standup; the documents make it a story.
"""

import os

LINE = (
    "Shipped: taught the printer to confess in writing. "
    "Today: two calendars both claim 9 a.m. "
    "Blocked: the office plant filed a complaint about my tone."
)


def check(text):
    assert "\n" not in text
    assert 1 <= len(text) <= 160
    assert len(text) == 148
    for label in ("Shipped:", "Today:", "Blocked:"):
        assert label in text
    assert "both claim 9 a.m." in text
    assert "filed a complaint" in text
    return text


def main():
    line = check(LINE)
    here = os.path.dirname(os.path.abspath(__file__))
    folder = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
