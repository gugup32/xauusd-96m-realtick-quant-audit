#!/usr/bin/env python3
"""
Binance USDT-M Perpetual Public Funding Rate & Volatility Snapshot (Zero Dependencies)
Demonstrates how real 8-hour funding drag impacts multi-day perpetual futures holds.

Full 4-Year (352K H1 bars + 44K Funding Prints) Pure-NumPy Walk-Forward AI Meta-Labeler:
https://xauquantlab.gumroad.com/l/xauusd-quant-v4  (Code QUANT10 for $10 OFF)
"""
from __future__ import annotations
import json
import urllib.request
from datetime import datetime, timezone

FAPI_BASE = "https://fapi.binance.com"
SYMBOLS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT"]


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "XAUQuantLab-Research/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def audit_symbol_funding(symbol: str, limit: int = 90) -> dict:
    """Fetch the last `limit` 8-hour funding prints (~30 days) for a Binance USDT-M perp."""
    url = f"{FAPI_BASE}/fapi/v1/fundingRate?symbol={symbol}&limit={limit}"
    rows = fetch_json(url)
    rates = [float(r["fundingRate"]) for r in rows]
    cum_30d_pct = sum(rates) * 100.0
    annualized_pct = (sum(rates) / max(len(rates), 1)) * 3.0 * 365.0 * 100.0
    latest_ts = datetime.fromtimestamp(rows[-1]["fundingTime"] / 1000.0, tz=timezone.utc)
    return {
        "symbol": symbol,
        "prints": len(rates),
        "latest_utc": latest_ts.strftime("%Y-%m-%d %H:%M UTC"),
        "latest_rate_pct": rates[-1] * 100.0,
        "cum_period_pct": cum_30d_pct,
        "annualized_long_carry_pct": annualized_pct,
    }


def main() -> None:
    print("=== Binance USDT-M Perpetual Real 8h Funding Drag Snapshot (Last 90 Prints / ~30d) ===")
    print(f"{'Symbol':<10} {'Latest Rate':>12} {'30d Sum (Long)':>16} {'Ann. Long Carry':>17}   {'Latest Print UTC'}")
    print("-" * 82)
    for sym in SYMBOLS:
        try:
            d = audit_symbol_funding(sym, limit=90)
            print(
                f"{d['symbol']:<10} {d['latest_rate_pct']:>+11.4f}% "
                f"{d['cum_period_pct']:>+15.3f}% {d['annualized_long_carry_pct']:>+16.2f}%   "
                f"{d['latest_utc']}"
            )
        except Exception as exc:
            print(f"{sym:<10} ERROR: {exc}")

    print("\nWhy this matters: backtests that ignore 8h funding rates overstate perpetual carry.")
    print("Full 4-Year 10-Coin Binance Walk-Forward AI Meta-Labeler + MT5 Gold EAs:")
    print("https://xauquantlab.gumroad.com/l/xauusd-quant-v4  (Use code QUANT10 for $10 OFF)")


if __name__ == "__main__":
    main()
