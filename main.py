"""Entry for the Viral AI One-Line Jokes bounty.

Writes one original joke line to /output/entry.txt.

The joke runs on an itinerary mechanism: the setup promises a
relaxing day, then the list contradicts it three times — fourteen
museums, three airports, lunch in another country — before the
final tag schedules the nap for next Tuesday, so the relaxation
itself is the last thing the plan gets around to. Each specific
number does separate work: the museum count shows over-planning,
the airports show scale blindness, Belgium shows geography
blindness, and Tuesday turns rest into a deferred task.
"""

from pathlib import Path

JOKE = (
    "My AI planned a relaxing day in Paris: 14 museums, 3 airports, "
    "lunch in Belgium, and a nap scheduled for next Tuesday."
)

TARGET = Path("/output/entry.txt")


def main() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
