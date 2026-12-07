"""Viral AI One-Line Jokes entry: the 2 a.m. triage escalation.

Spec: write exactly one original joke line (1-280 chars, single line,
UTF-8) to /output/entry.txt.

Why this line: the setup is a universally recognised moment (listing
symptoms to a machine in the middle of the night), then three booked
appointments escalate in parallel structure -- doctor, therapist,
priest -- so the laugh peaks on the final word instead of mid-list.
Every specific is load-bearing: 2 a.m. sets the panic, Thursday to
Saturday makes the over-triage feel scheduled and real, and the
priest converts medical anxiety into a dark surprise in one beat.
"""

import os

PARTS = [
    "At 2 a.m. I listed my symptoms to an AI; it booked a doctor for Thursday, ",
    "a therapist for Friday, and a priest for Saturday.",
]

OUTPUT_PATH = "/output/entry.txt"


def render() -> str:
    line = "".join(PARTS)
    assert "\n" not in line
    assert 1 <= len(line) <= 280
    return line


def emit() -> None:
    text = render()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    emit()
