# Locked Changed-Input Record — complete before the test

**Status: complete — prediction committed before execution; result recorded below.**

This record documents a prediction committed before the test and the subsequent observed result. Do not backdate the prediction.

## Prediction written before execution

- Author: Josiah Shepson
- Local date/time and time zone: 2026-11-22 13:34 EST
- Exact changed input: With the 59-month return window, 0.0% reserve setting (mechanics-only scenario), and 0.0 percentage-point estimate haircut held constant, increase explicit costs from 0 to 25 basis points.
- Prediction: Gross estimated return and the lowest-volatility candidate weights should not change because the cost deduction is applied after gross-return estimation. Net estimated return should fall by 0.25 percentage points, but remain above the 6.5% floor, so the candidate should remain SPY 75% / VOO 25%. The 20-point weight-shift stop condition should not trigger; this remains a mechanics-only scenario and does not cure the actual 3.0% reserve-rule failure.
- Why: The app subtracts `cost_bps / 10000` from gross return for every candidate. A 25-basis-point cost is therefore a uniform 0.25-percentage-point reduction and should not alter the relative volatility ranking or the weights while the net-return floor remains satisfied.
- Commit SHA made before execution: `f90258eb5665e6e9543c0b4b4cda75851b784b0d` (the historical prediction commit; this SHA annotation was added after the result so the audit trail is easy to verify)

## Result written after execution

- Command/run: `python3 -c 'import app; ... app.optimize(means, vols, corr, 25, 0, 0) ...'` from `project-2-submission`, using the same app functions as the 59-month, 0.0% reserve mechanics-only screen.
- Actual result: The candidate remained QQQ 0% / SPY 75% / NVDA 0% / VOO 25%. Gross estimated return was 13.105901%, net estimated return was 12.855901%, and volatility was 15.555866%. The result continued to fail Meridian's actual 3.0% reserve rule.
- Reconciliation: The result matched the prediction: the 25-basis-point cost reduced net estimated return by 0.25 percentage points without changing gross return, volatility, or weights. The 20-point weight-shift stop did not trigger for this cost test, but the recommendation remains reject / research pilot only because the actual reserve rule has no eligible sleeve.
- Commit SHA preserving result: `87878f6567537f1db12d363b7773a779a273af68`

The 59-versus-36-month comparison is already disclosed in this project and cannot honestly be a fresh prediction. Choose a new, precisely stated stress setting, make your prediction with AI off, commit it, then run only that setting and reconcile the result.
