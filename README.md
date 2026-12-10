# XAUUSD 96.7M Real-Tick Quant Audit & Binance 4Y Funding Research (`XAU Quant Lab`)

![XAU Quant Lab Overview](gumroad_cover_1280x720.png)

> **No fake 1-minute OHLC screenshots. No martingale. No grid.**  
> Independent quantitative audit of **8 Gold (`XAUUSD`) intraday architectures** across **4 years (`2022–2026`) & 96.7M Real Ticks (`Model=4`, `50ms` & `250ms` execution delay, `$11/lot` RT)** + **4-Year Binance USDT-M Perpetual Walk-Forward AI Meta-Labeling** (`352K` H1 bars + `44K` exact 8h Funding Rate prints).

[![FREE 1-Page Audit PDF ($0)](https://img.shields.io/badge/FREE_1--Page_Audit_PDF-$0-2ea44f?style=for-the-badge)](https://xauquantlab.gumroad.com/l/free-xauusd-audit)
[![Full MT5 EAs + Binance AI ($10 OFF: QUANT10)](https://img.shields.io/badge/Full_Open--Source_Toolkit-$10_OFF_(QUANT10)-f59e0b?style=for-the-badge)](https://xauquantlab.gumroad.com/l/xauusd-quant-v4)
[![YouTube Live Demo Updates](https://img.shields.io/badge/YouTube-@XAUQuantLab-ff0000?style=for-the-badge)](https://www.youtube.com/@XAUQuantLab)

---

## 1. Why 95% of Gold (`XAUUSD`) Bots Fail Live

![8 Gold Strategies Real-Tick Audit](social_infographic_8strategies.png)

When we audited 8 popular intraday Gold strategy families on real broker data (`2025` In-Sample vs `2026` Blind Out-of-Sample + MT5 `Model=4` Every Tick Based on Real Ticks):

| Strategy Family | 1m OHLC / In-Sample | Real Ticks / Blind OOS | Verdict |
| :--- | :---: | :---: | :--- |
| M5 3-Layer Multi-Entry / Averaging | `+349%` | **`-92.1%` (PF `0.75`)** | Collapsed instantly on real tick fill order |
| Fixed `$10` SL VWAP Pullback | Profitable in calm regimes | **`61.4%` DD (PF `1.03`)** | Destroyed by 2026 ATR regime expansion |
| ICT Liquidity Sweeps / Asian Mean-Rev | Mixed | **PF `0.93 – 0.98`** | Failed blind out-of-sample |
| **Dual-TF Closed-Bar Micro-CTA (`v4 M5`)** | **`+106.5%` (50ms)** | **`+102.7%` at `250ms` delay!** | **Survived 4Y (`$1,000 -> $5,863`, `23.0%` DD)** |
| **H1 Swing Donchian + Chandelier (`v3 H1`)** | **`+122.7%` (96.7M ticks)** | **PF `1.68` (`~8 trades/mo`)** | **Manual-friendly, survived 4Y (`20.2%` DD)** |

---

## 2. Verified MT5 Strategy Tester Results (`$1,000` Start, `1%` Risk, `$11/lot` RT)

| Configuration | Horizon & Modeling | Net Return | Profit Factor | Sharpe | Max Eq DD | Trades |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **`v4 M5` Risk 1%** | 1Y 96.7M Real Ticks (`50ms`) | **`+$1,065` (`+106.5%`)** | `1.25` | `5.86` | `22.6%` | `575` |
| **`v4 M5` 250ms Stress** | 1Y 96.7M Real Ticks (`250ms`) | **`+$1,027` (`+102.7%`)** | `1.24` | `5.55` | `23.4%` | `575` |
| **`v4 M5` 4-Year Audit** | 4Y (`2022.12–2026.12`) | **`+$4,863` (`+486.3%`)** | `1.24` | `4.07` | `23.05%` | `2,156` |
| **`v4 M5` Small `$200` Demo** | 4Y (`2022.12–2026.12`) | **`$200 -> $5,245` (`+2,522%`)** | `1.24` | — | `43.26%` | Green all 4 yrs |
| **`v4 M15` Session (`07–17 UTC`)** | 4Y (`2022.12–2026.12`) | **`+$1,721` (`+172.1%`)** | `1.41` | — | `15.04%` | Green all 4 yrs |
| **`v3 H1` Donchian-20 + Chandelier** | 1Y 96.7M Real Ticks (`50ms`) | **`+$1,227` (`+122.7%`)** | **`1.68`** | — | `26.3%` | `~8/mo` |

**Honest Tradeoffs (Read Before Running Anything):**
- Trend-following win rate on M5 is only **`~35.3%`** — streaks of **13–15 consecutive small stop-outs** occurred across 4 years.
- Quiet sideways Gold years (`2023: +15%`, `2024: -1%` on M5) stay flat before trending regimes (`2025–2026`) produce the bulk of returns.
- Moving Stop-Loss to breakeven at `+1R` **degraded** expectancy on XAUUSD due to retest wicks; strictly closed-bar **Chandelier Trailing (`3.0x–3.5x ATR`)** outperformed early breakeven.

### Official MT5 Equity Proofs

| 4-Year `v4 M5` (`$1,000 -> $5,863`, `23.05%` DD) | 1-Year `250ms` Stress Test (`+$1,027`, `23.4%` DD) |
| :---: | :---: |
| ![4Y M5 Equity](mt5_4Y_v4_M5_1K_Risk1pct.png) | ![250ms Stress Equity](mt5_v4_1Y_RT_M5_Risk1pct_250ms.png) |

---

## 3. Binance USDT-M Perpetual 4-Year Walk-Forward AI Meta-Labeling (`2022–2026`)

Tested across **10 major perpetual futures** (`BTC, ETH, SOL, BNB, XRP, DOGE, ADA, AVAX, LINK, LTC`) with **`352,730` H1 bars**, taker fees, and **`44,090` exact 8-hour funding prints** — strictly causal walk-forward retraining (zero look-ahead):

| System | 4-Year Net Return | Max Drawdown | Year-by-Year (`Y1 / Y2 / Y3 / Y4`) |
| :--- | :---: | :---: | :---: |
| Buy & Hold `BTC` (during Year-4 `-46%` crash) | Volatile | `67.2%` | Deep `-46%` Year-4 drawdown |
| Raw H4 Donchian Baseline | `+260%` | `39.4%` | High chop drawdown |
| **Walk-Forward AI-Filtered H4 (`P >= 0.45`)** | **`+278%`** | **`29.9%`** | Cuts chop DD by `~9.5%` |
| **`50/50` Blend (`AI-H4 + H8`)** | **`+263%`** | **`23.0%`** | **`+54% / +28% / +54% / +20%`** (Green all 4 yrs!) |

---

## 4. Free Open-Source Utilities Included in This Repo (Zero Dependencies!)

Run directly with standard Python 3 (no API keys or pip packages required):

### A. XAUUSD Dynamic ATR Lot Sizer & 1,000-Run Trend Monte Carlo
Verifies exact dynamic lot sizing (`1%` equity risk scaled by `2.0x ATR(14)`) and proves mathematically why `5%–10%` risk blows up during 13-trade trend losing streaks while `1%` risk compounds:
```bash
python xauusd_atr_risk_simulator.py --equity 1000 --risk 1.0 --atr 4.5 --sl-mult 2.0
```

### B. Live Binance USDT-M Perpetual 8h Funding Drag Checker
Fetches the last 90 public 8-hour funding prints (~30 days) for `BTC, ETH, SOL, BNB` to inspect real carry cost:
```bash
python binance_perp_funding_checker.py
```

### C. Free 1-Page Printable Manual Cheat Sheet PDF
Included locally in [`FREE_XAUUSD_Audit_CheatSheet.pdf`](FREE_XAUUSD_Audit_CheatSheet.pdf) or grab the latest release + live updates for **`$0`** on Gumroad:  
👉 **[Download FREE 1-Page Audit & Manual Rules (`$0`)](https://xauquantlab.gumroad.com/l/free-xauusd-audit)**

---

## 5. Want the Complete Unlocked Source Code?

If you want to skip weeks of MQL5 coding, real-tick debugging, and Binance data plumbing, the complete **XAU Quant Lab Toolkit v4** is available with **100% unlocked source code** (and `InpDemoOnlyGuard = true` safety by default):

- **Starter Edition (`$29` -> `$19` with code `QUANT10`):**
  - Unlocked `.mq5` source + compiled `.ex5` for **`ExnessZero_XAU_CTA_v3`** (H1 Swing) & **`ExnessZero_XAU_Scalper_v4`** (M5/M15 Micro-CTA)
  - 6 audited `.set` presets (`$200`, `$500`, `$1,000` M5, M15 Session, H1 Swing)
  - 5-page **Gold Quant Playbook v4 PDF** + full MT5 HTML/PNG real-tick audit reports
- **Pro Quant Bundle (`$49` -> `$39` with code `QUANT10`):**
  - Everything in Starter **PLUS** the complete **Pure-NumPy 4-Year Binance USDT-M Walk-Forward AI Meta-Labeling Python Suite** (data downloader, funding aligner, walk-forward engine, 47-month Kelly/Burner simulator, and Playbook).

👉 **[Get the Full Toolkit (`$10 OFF` with code `QUANT10`)](https://xauquantlab.gumroad.com/l/xauusd-quant-v4)**  
📺 **[Watch Daily Transparent Live Demo Updates on YouTube (`@XAUQuantLab`)](https://www.youtube.com/@XAUQuantLab)**

---

## 6. Tested Broker Environment (96.7M Real-Tick Audit)

All XAUUSD real-tick backtests (`$11/lot` RT stress test) and our live `$1,000` forward-test Demo run on **Exness MetaTrader 5 (Zero Account)**:
- **Open Exness Zero Account (Web — All Countries):** https://one.toexness.com/a/oshd0naelx
- **Mobile Sign-Up Link:** https://one.toexness.com/a/oshd0naelx?platform=mobile
- **Partner Code:** `oshd0naelx`

*(Partner disclosure: partner link at zero extra cost to you — spreads and commissions remain identical. Always forward-test on a Demo account first.)*

---

*Disclaimer: All code, backtests, and research in this repository are strictly for educational and quantitative research purposes — not financial advice. Past performance (including 96.7M real-tick and 4-year audits) does not guarantee future results. Always verify on a Demo account first.*
