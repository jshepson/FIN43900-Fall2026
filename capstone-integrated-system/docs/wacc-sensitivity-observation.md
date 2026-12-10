# WACC Sensitivity Observation

**Classification:** ordinary manually run sensitivity observation. This is not the required Locked Changed-Input Record because no pre-run Git commit exists for this scenario.

## Inputs held and changed

| Input | Base | Stress |
|---|---:|---:|
| WACC | 10.0% | 7.0% |
| Terminal growth | 3.0% | 3.0% |
| Reference price | $223.67 | $223.67 |
| Guarded AI modifier | `reduce` | `reduce` |

## Observed app output

| Output | Base | Stress |
|---|---:|---:|
| Intrinsic value per share | $176.67 | $315.17 |
| DCF gap | −21.01% | +40.91% |
| Corporate action | DEFER | CONSIDER |
| Proposed NVDA weight | 0.0% | 0.0% |
| Allocation action | DO NOT ADD NVDA | DO NOT ADD NVDA |

## Decision interpretation

The lower-WACC scenario changes the corporate result to CONSIDER and clears the valuation side of the allocation gate. It does not change the proposed NVDA allocation because the guarded AI modifier remains `reduce`; the app requires both a DCF gap of at least +20% and a `hold` modifier before it can permit a 5% sleeve.

## Reproducibility

Start the app with `python3 app.py`, open `http://127.0.0.1:8000`, set WACC to 7 and terminal growth to 3, then select **Run**. The displayed values above were manually observed in the browser on 2026-12-10.
