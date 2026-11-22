# Project 2 Input Ledger

This ledger identifies every input that can change the displayed decision or calculation. It is an audit record, not a claim that historical estimates are forecasts.

| Input | Value / definition | Provider or owner | Date / availability | Use and control |
|---|---|---|---|---|
| Prices | Monthly adjusted closes for QQQ, SPY, NVDA, and VOO | Yahoo Finance, downloaded with `yfinance` | Downloaded 2026-10-22; observations 2021-11-01 through 2026-10-01 | Frozen in `data/prices.csv`; no live download at run time. Adjusted-close history may be vendor-revised. |
| Return sample | Simple adjacent-month return `(P_t / P_(t-1)) - 1` | Student-defined method | As-of 2026-10-01 | Driver panel bounds the trailing sample to 36–59 returns; base is 59. |
| Gross estimate | Arithmetic mean of monthly returns × 12 | Student-defined method | Calculated from frozen sample | Historical estimate only; not a forecast. |
| Volatility / correlation | Sample monthly standard deviation × √12; correlations from the same return sample | Student-defined method | Calculated from frozen sample | Used for the grid ranking and inverse-volatility baseline. |
| Candidate weights | Long-only QQQ/SPY/NVDA/VOO weights, 5% increments, sum to 100% | Student-defined method | Calculated at run time | Lowest volatility subject to the stated net-estimate floor. |
| Net-estimate floor | 6.5% annually | Classroom modeling assumption | Set for Project 2 | Applied uniformly to candidate screening; not Meridian's investment objective. |
| Explicit cost | 0–500 basis points, deducted uniformly from gross estimate | User-controlled stress assumption | Set at run time; base 0 bps | Does not change gross estimate. |
| Estimate haircut | 0–20 percentage points, deducted after costs | User-controlled stress assumption | Set at run time; base 0 points | Makes the historical estimate more conservative. |
| Reserve minimum | Meridian requires 3.0% for four quarterly payouts | Meridian mandate, `mandate_reference.py` | Project mandate | Base/reset is 3.0%. The source universe has 0% reserve-eligible weight; a positive setting is infeasible by design. |
| Stability threshold | More than 20 percentage points of total weight shift is material | Student predeclared control | Project 2 | 59-return versus 36-return mechanics-only check shifts 25 points and stops adoption. |
| Decision capital / horizon | $100m reserve; seven-year horizon; annual rebalancing | Meridian mandate, `mandate_reference.py` | Project mandate | Frames the recommendation; it is not an optimizer input. |

## Deliberate limits

The app cannot verify five-day liquidity, company-exposure look-through, turnover, an explicit transaction-cost model, a calendar-year loss rule, or the full CPI-plus-4%-net objective from this four-ticker CSV. Each is therefore a hard reason not to adopt the output, rather than an assumption silently passed by the model.
