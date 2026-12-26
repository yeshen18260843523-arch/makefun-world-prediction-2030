"""Emit a one-line forecast for everyday life in 2030.

The entry is deliberately domestic rather than grand: smart appliances
may get better at shopping and judging us, but the oldest household
argument is unlikely to retire.
"""

from pathlib import Path


FORECAST_2030 = (
    "By 2030, my fridge will auto-order oat milk, judge my 2 a.m. cheese, "
    "and still lose every argument to a note on its door: we have food at home."
)
CHARACTER_CEILING = 180
OUTPUT_DESTINATION = Path("/output/entry.txt")


def inspect_forecast(candidate: str) -> dict[str, object]:
    """Return simple facts used to keep the forecast contest-ready."""
    return {
        "characters": len(candidate),
        "contains_line_break": "\n" in candidate or "\r" in candidate,
        "has_surrounding_space": candidate != candidate.strip(),
    }


def assert_forecast_is_valid(candidate: str) -> None:
    """Reject empty, multiline, padded, or overlong predictions."""
    facts = inspect_forecast(candidate)

    if not candidate:
        raise ValueError("The 2030 forecast must not be empty.")
    if facts["contains_line_break"]:
        raise ValueError("The 2030 forecast must fit on one line.")
    if facts["has_surrounding_space"]:
        raise ValueError("The 2030 forecast must not be padded with spaces.")
    if int(facts["characters"]) > CHARACTER_CEILING:
        raise ValueError(
            f"The forecast has {facts['characters']} characters; "
            f"the ceiling is {CHARACTER_CEILING}."
        )


def publish_forecast(candidate: str, destination: Path) -> None:
    """Write the validated forecast and echo it for the runner log."""
    assert_forecast_is_valid(candidate)
    if destination.name != "entry.txt":
        raise ValueError("The forecast must be published as entry.txt.")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(candidate + "\n", encoding="utf-8")
    print(candidate)


def main() -> None:
    publish_forecast(FORECAST_2030, OUTPUT_DESTINATION)


if __name__ == "__main__":
    main()
