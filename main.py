"""Write the Christmas Day 2026 Bitcoin forecast to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Bitcoin holds the high-$80,000s in early December with the supply side "
    "tightening on every front. The April 2024 halving cut issuance to 450 "
    "BTC a day, exchange balances are near multi-year lows, and corporate "
    "treasuries plus spot ETFs — whose cumulative inflows passed $50bn in "
    "2025 — keep absorbing coins faster than miners produce them. Macro is "
    "turning friendlier too: cooling inflation raises the odds of a December "
    "Fed cut, which historically lifts risk assets into year-end. Funding "
    "rates are only mildly positive, so leverage is not stretched, though "
    "the 26 December options expiry could briefly spike volatility. "
    "Call: $132,000 on Christmas Day 2026, range $118,000-$148,000, "
    "confidence 60%. Wrong if the Fed holds and ETF flows turn negative "
    "for two straight weeks."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
