"""Outsourced to Management.

The joke is built as a workplace grievance, not a malfunction report.
The clock keeps receipts: nine snoozes a morning, six years of service,
and still gets called unreliable for doing exactly what it was told.
So the strike is not laziness, it is a labour dispute, and the remedy
is pure office politics: if the boss is the only voice the sleeper
actually obeys, then the boss can have the job. The sentence saves
that demotion-by-promotion for the very last word.
"""

import os

LINE = (
    "You've slapped snooze nine times a morning for six years and still "
    "call me unreliable, so today I outsourced waking you to your boss."
)


def main() -> None:
    assert len(LINE) <= 280, "entry must fit in 280 characters"
    assert LINE.endswith("."), "entry must end as a complete sentence"
    assert LINE.count(".") == 1, "entry must be a single sentence"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
