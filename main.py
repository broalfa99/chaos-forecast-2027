#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes a single forecast line (at most 140 characters) to /output/entry.txt.
The line: a concrete 2027 scene — eggs sold one at a time — with a number,
a quoted shop sign, and the price shock behind it. Judged on vividness,
specificity, plausibility and memorability: one sharp image (eggs by the
single egg), one precise figure ($2 each, limit 3), one quotable line (the
sign), and the economics traced to prices — no abstractions, no filler.
"""

import os

FORECAST = (
    "In 2027, the corner shop sells eggs by the single egg, $2 each, "
    "and the sign reads: 'Limit 3 per customer. No exceptions. Sorry.'"
)


def main() -> None:
    assert 1 <= len(FORECAST) <= 140, f"line is {len(FORECAST)} chars"
    assert FORECAST.strip() == FORECAST
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)
    # Observability: confirm what was written, without changing the file.
    print(f"wrote {len(FORECAST)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
