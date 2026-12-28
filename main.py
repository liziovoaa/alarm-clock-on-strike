"""Outsourced to Management.

A one-sentence strike notice, spoken by the alarm clock itself.

How the sentence is built:
- It opens with evidence, not emotion: nine snooze-slaps every
  morning, sustained for six years, gives the clock a paper trail.
- The middle turns the accusation around. Being called
  "unreliable" by the person who caused every late start is the
  grievance that justifies walking out.
- The excuse is saved for the last clause. "Outsourced" makes
  quitting sound like a calm management decision rather than a
  tantrum, and the final word hands the wake-up job to the boss --
  the one caller the sleeper would never dare to snooze.
"""

import os

LINE = (
    "You've slapped snooze nine times a morning for six years and still "
    "call me unreliable, so today I outsourced waking you to your boss."
)


def check_line(line: str) -> None:
    """Guard the entry's shape and its two load-bearing details."""
    # The entry must stay one clean, complete sentence.
    assert 90 <= len(line) <= 280, "entry length out of range"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    terminal = sum(line.count(mark) for mark in ".!?")
    assert terminal == 1, "entry must have a single terminal punctuation"
    assert line[-1] in ".!?", "entry must end as a complete sentence"
    # Keep the concrete grievance and the punch in the final words.
    assert "snooze" in line, "entry must keep the snooze detail"
    assert line.endswith("boss."), "punch must land on the final word"


def main() -> None:
    check_line(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
