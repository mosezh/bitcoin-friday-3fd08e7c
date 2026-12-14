"""Render the BTC-18DEC26 call from a fixed Deribit observation."""

from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


# Best prices at 2026-12-14 14:01:52.248 UTC, quoted in USD.
BEST_BID = Decimal("46762.50")
BEST_ASK = Decimal("46780.00")
SPOT_INDEX = Decimal("46813.51")

# Trades in the six hours ending at 14:00 UTC, counted once per trade ID.
BELOW_INDEX = 519
TRADE_COUNT = 520


def forecast_line() -> str:
    if not 0 < BEST_BID <= BEST_ASK:
        raise ValueError("Expected positive, uncrossed prices for BTC-18DEC26")
    if not 0 < BELOW_INDEX <= TRADE_COUNT or 2 * BELOW_INDEX <= TRADE_COUNT:
        raise ValueError("The observation must show most trades below the index")

    midpoint = (BEST_BID + BEST_ASK) / 2
    dollars = midpoint.quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    if dollars >= SPOT_INDEX:
        raise ValueError("The rounded forecast no longer describes a decline")

    return (
        f"I see BTC easing to ${dollars:,} at Deribit's Dec 18 expiry because "
        f"{BELOW_INDEX} of {TRADE_COUNT} trades in Friday's contract were below "
        "the spot index on Monday, 08:00-14:00 UTC."
    )


def render_entry() -> bytes:
    message = forecast_line()
    if not 1 <= len(message) <= 160 or not message.strip():
        raise ValueError("Entry must contain 1 to 160 characters")
    if not message.isprintable() or message.count("$") != 1:
        raise ValueError("Expected a single printable line with one USD target")
    return message.encode("utf-8")


def main() -> None:
    content = render_entry()
    # On Windows a drive-less root points outside the local working directory.
    destination = Path("/output/entry.txt")
    if not destination.is_absolute():
        destination = Path("output/entry.txt")
    destination.parent.mkdir(exist_ok=True)
    destination.write_bytes(content)


if __name__ == "__main__":
    main()
