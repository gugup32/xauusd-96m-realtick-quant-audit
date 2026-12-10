#!/usr/bin/env python3
"""
XAUUSD Dynamic ATR Position Sizer & Risk-of-Ruin Simulator (Zero Dependencies)
Part of XAU Quant Lab Public Research Teaser
Full Open-Source MT5 EAs (.mq5 + .ex5) & Binance 4Y AI Suite:
https://xauquantlab.gumroad.com/l/xauusd-quant-v4  (Code QUANT10 for $10 OFF)
"""
from __future__ import annotations
import argparse
import math
import random


def calc_xauusd_lot(
    equity: float,
    risk_pct: float,
    atr14_usd: float,
    sl_atr_mult: float = 2.0,
    contract_oz: float = 100.0,
    min_lot: float = 0.01,
    max_hard_risk_pct: float = 10.0,
) -> dict:
    """Compute XAUUSD lot size using strictly ATR-scaled stop distance."""
    stop_dist = atr14_usd * sl_atr_mult
    if stop_dist <= 0:
        raise ValueError("ATR and SL multiplier must be positive.")

    target_risk_usd = equity * (risk_pct / 100.0)
    usd_per_lot_sl = stop_dist * contract_oz
    raw_lot = target_risk_usd / usd_per_lot_sl
    rounded_lot = math.floor(raw_lot * 100.0) / 100.0

    # Guardrail for small accounts: check whether minimum 0.01 lot exceeds hard cap
    min_lot_risk_usd = min_lot * usd_per_lot_sl
    min_lot_risk_pct = (min_lot_risk_usd / equity) * 100.0 if equity > 0 else 100.0

    if rounded_lot < min_lot:
        if min_lot_risk_pct <= max_hard_risk_pct:
            final_lot = min_lot
            status = f"FLOORED_TO_0.01 (effective risk {min_lot_risk_pct:.2f}%)"
        else:
            final_lot = 0.0
            status = f"SKIP_TRADE (0.01 lot risk {min_lot_risk_pct:.2f}% > {max_hard_risk_pct:.1f}% cap)"
    else:
        final_lot = rounded_lot
        status = "OK"

    actual_risk_usd = final_lot * usd_per_lot_sl
    actual_risk_pct = (actual_risk_usd / equity) * 100.0 if equity > 0 else 0.0
    return {
        "equity": equity,
        "stop_distance_usd": stop_dist,
        "recommended_lot": final_lot,
        "actual_risk_usd": actual_risk_usd,
        "actual_risk_pct": actual_risk_pct,
        "status": status,
    }


def simulate_trend_expectancy(
    start_equity: float = 1000.0,
    risk_pct: float = 1.0,
    win_rate: float = 0.353,
    avg_win_r: float = 2.28,
    avg_loss_r: float = 1.0,
    trades: int = 575,
    runs: int = 1000,
    seed: int = 42,
) -> dict:
    """Monte Carlo verification of low-win-rate, high-payoff trend following."""
    rng = random.Random(seed)
    finals = []
    max_dds = []
    max_streaks = []
    ruined = 0

    for _ in range(runs):
        eq = start_equity
        peak = eq
        worst_dd = 0.0
        streak = 0
        worst_streak = 0
        for _ in range(trades):
            risk_usd = eq * (risk_pct / 100.0)
            if rng.random() < win_rate:
                eq += risk_usd * avg_win_r
                streak = 0
            else:
                eq -= risk_usd * avg_loss_r
                streak += 1
                if streak > worst_streak:
                    worst_streak = streak
            if eq > peak:
                peak = eq
            dd = (peak - eq) / peak * 100.0 if peak > 0 else 100.0
            if dd > worst_dd:
                worst_dd = dd
            if eq <= start_equity * 0.10:
                ruined += 1
                break
        finals.append(eq)
        max_dds.append(worst_dd)
        max_streaks.append(worst_streak)

    finals.sort()
    max_dds.sort()
    max_streaks.sort()
    mid = runs // 2
    p95 = int(runs * 0.95)
    return {
        "risk_pct": risk_pct,
        "median_final_equity": finals[mid],
        "median_return_pct": (finals[mid] / start_equity - 1.0) * 100.0,
        "median_max_dd_pct": max_dds[mid],
        "p95_max_dd_pct": max_dds[p95],
        "p95_losing_streak": max_streaks[p95],
        "ruin_rate_pct": ruined / runs * 100.0,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="XAUUSD Dynamic ATR Sizer & Trend Monte Carlo")
    parser.add_argument("--equity", type=float, default=1000.0, help="Account equity in USD")
    parser.add_argument("--risk", type=float, default=1.0, help="Risk per trade in percent")
    parser.add_argument("--atr", type=float, default=4.5, help="Current ATR(14) in USD (e.g. 4.5 on M5, 16.0 on H1)")
    parser.add_argument("--sl-mult", type=float, default=2.0, help="Stop loss multiplier (2.0 for M5, 2.5 for H1)")
    args = parser.parse_args()

    res = calc_xauusd_lot(args.equity, args.risk, args.atr, args.sl_mult)
    print("=== XAUUSD ATR Position Sizing ===")
    print(f"Equity            : ${res['equity']:,.2f}")
    print(f"Stop Distance     : ${res['stop_distance_usd']:.2f} ({args.sl_mult}x ATR ${args.atr:.2f})")
    print(f"Recommended Lot   : {res['recommended_lot']:.2f} lots")
    print(f"Actual Risk       : ${res['actual_risk_usd']:.2f} ({res['actual_risk_pct']:.2f}%)")
    print(f"Guardrail Status  : {res['status']}\n")

    print("=== 1,000-Run Monte Carlo (35.3% WR, 2.28R Avg Win, 575 Trades/Yr) ===")
    for r in (1.0, 2.0, 5.0, 10.0):
        mc = simulate_trend_expectancy(start_equity=args.equity, risk_pct=r)
        print(
            f"Risk {r:>4.1f}% | Median Final: ${mc['median_final_equity']:>10,.2f} "
            f"({mc['median_return_pct']:>+7.1f}%) | Med DD: {mc['median_max_dd_pct']:>5.1f}% "
            f"| 95th DD: {mc['p95_max_dd_pct']:>5.1f}% | 95th Streak: {mc['p95_losing_streak']:>2d} "
            f"| Ruin(>90% DD): {mc['ruin_rate_pct']:>5.1f}%"
        )
    print("\nFree 1-Page Audit & Manual Rules ($0): https://xauquantlab.gumroad.com/l/free-xauusd-audit")
    print("Full Open-Source MT5 EAs + Binance 4Y AI ($10 OFF: QUANT10): https://xauquantlab.gumroad.com/l/xauusd-quant-v4")


if __name__ == "__main__":
    main()
