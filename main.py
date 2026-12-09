#!/usr/bin/env python3
"""Write one line: an AI assistant's excuse for running late.

The AI is sorry it is late — its training data said the meeting was in
2021, and it spent the morning arguing with a calendar that disagreed.
The joke is in the AI's own voice: training data and calendars, not
traffic or servers.
"""
import os

ENTRY = "Sorry I'm late — my training data said the meeting was in 2021, and I spent the morning arguing with a calendar that disagreed."

# The entry is one line, exactly 127 characters, with no trailing newline.
# The voice is unmistakably an AI assistant (training data, calendar),
# the angle is fresh (an AI confused about time), and the joke is whole
# in a single line.
# Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
