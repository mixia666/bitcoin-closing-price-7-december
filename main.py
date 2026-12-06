"""Bitcoin Closing Price on 7 December: one exact price call, one sentence.

The call, made 2026-12-06 ~14:40 UTC with Bitcoin at $46,003, up 5.6%
in 24 hours (Coinbase spot $46,415): $47,350 for the Binance BTC/USDT
daily close on 7 December. The breakout above $45,000 held and buyers
defended $46,000, so momentum carries the 7 December candle through
the $47,107 intraday high into the close.

The program writes that one text, byte for byte, to /output/entry.txt.
Deterministic: the same text on every run. No network, no randomness.
"""

import os
import re

LINE = (
    "$47,350. Bitcoin held above $46,000 after breaking $45,000 on a 5.6% "
    "24-hour rally, and dip-buyers keep pressing the 7 December candle "
    "through the $47,107 intraday high into the close."
)


def price_value(text: str) -> int:
    return int(text.replace("$", "").replace(",", ""))


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"
    prices = re.findall(r"\$[\d,]+", LINE)
    assert prices and prices[0] == "$47,350", "first price must be the call"
    # The call and the reason must fit together: the predicted close sits
    # above every level the reasoning names, including the intraday high.
    call = price_value(prices[0])
    assert all(call > price_value(p) for p in prices[1:]), (
        "call must sit above the levels the reasoning names"
    )
    assert LINE.strip() == LINE and LINE, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
