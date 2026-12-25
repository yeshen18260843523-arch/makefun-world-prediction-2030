"""One eerily plausible forecast for everyday life in 2030."""

from pathlib import Path

# The forecast is a small loop: people will buy disconnection,
# then immediately document the purchase online.
FORECAST_PARTS = (
    "In 2030, people will pay extra for restaurants with no Wi-Fi, ",
    "then spend dinner photographing the sign proving they disconnected.",
)
FORECAST_LIMIT = 180
PREFERRED_LIMIT = 160


def assemble_forecast(parts: tuple[str, ...]) -> str:
    forecast = "".join(parts)
    if "\n" in forecast:
        raise ValueError("a one-line prediction cannot wrap itself")
    if len(forecast) > FORECAST_LIMIT:
        raise ValueError(f"forecast runs {len(forecast)} chars, over {FORECAST_LIMIT}")
    if not forecast.startswith("In 2030,"):
        raise ValueError("date the prophecy before delivering it")
    return forecast


def seal_the_envelope() -> None:
    forecast = assemble_forecast(FORECAST_PARTS)
    if len(forecast) > PREFERRED_LIMIT or "Wi-Fi" not in forecast:
        raise ValueError("keep it under 160 chars and keep the Wi-Fi irony")
    try:
        capsule = Path("/output")
        capsule.mkdir(parents=True, exist_ok=True)
        (capsule / "entry.txt").write_text(forecast, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(forecast, encoding="utf-8")
    print(forecast)


if __name__ == "__main__":
    seal_the_envelope()
