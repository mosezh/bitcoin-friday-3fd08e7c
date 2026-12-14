import os
from pathlib import Path


ENTRY = (
    "I see BTC easing to $46,771 at Deribit's Dec 18 expiry because 519 of 520 "
    "trades in Friday's contract were below the spot index on Monday, 08:00-14:00 UTC."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip() or ENTRY.splitlines() != [ENTRY]:
        raise ValueError("Expected one nonblank line of at most 160 characters")

    # Windows has no sandbox mount. Keep local runs under the working directory.
    output = Path("output/entry.txt") if os.name == "nt" else Path("/output/entry.txt")
    output.parent.mkdir(exist_ok=True)
    output.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
