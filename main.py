"""Outsourced to Management -- a one-sentence excuse from the alarm clock.

Construction notes: the clock speaks as a long-serving employee filing
a grievance, not as a broken gadget. Two concrete receipts open the
sentence -- nine snooze-slaps a morning, six years of it -- so the
strike feels earned rather than random. The insult in the middle
("unreliable") flips the blame back onto the sleeper, who caused every
late start. Then the excuse itself is withheld until the final clause,
where "outsourced" reframes quitting as a management decision, and
the very last words hand the job to the one person whose call the
sleeper would never dare snooze: the boss.
"""

import os

LINE = (
    "You've slapped snooze nine times a morning for six years and still "
    "call me unreliable, so today I outsourced waking you to your boss."
)


def main() -> None:
    assert 90 <= len(LINE) <= 280, "entry length out of range"
    assert LINE.endswith("."), "entry must end as a complete sentence"
    terminal = sum(LINE.count(mark) for mark in ".!?")
    assert terminal == 1, "entry must be a single sentence"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
