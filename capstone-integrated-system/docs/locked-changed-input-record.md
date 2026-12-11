# Locked Changed-Input Record

**Status: complete.** I wrote the prediction below myself with AI off before running the test, committed and pushed it before execution, then appended the observed result in a separate commit. I did not backdate or fabricate either event.

## Prediction written before execution (AI off)

| Local timestamp / time zone | Pre-run commit SHA | Changed input, old → new value/units | Human prediction and why | Expected direction | Expected decision effect |
|---|---|---|---|---|---|
| 2026-12-10 20:40 EST | f773d558189e4c464594d31548103b8be7894393 | Terminal growth: 3.0% → 2.0%; WACC remains 10.0% | I think the intrinsic value and valuation gap will both increase, while the recommendation will not change. I wrote this prediction myself with AI off before running the test. | Intrinsic value and valuation gap increase | Recommendation remains 0% NVDA / DO NOT ADD NVDA |

## Result recorded after execution

| Run command / timestamp | Actual old/new outputs | Actual decision effect | Reconciliation or failure diagnosis | Post-run commit SHA |
|---|---|---|---|---|
| 2026-12-10 20:44 EST; `python3 -c 'from app import run; ... run({"wacc":["10"], "terminal_growth":["2"]})'` | Intrinsic value: $176.67 → $158.85; DCF gap: −21.01% → −28.98%; corporate action: DEFER → DEFER; AI modifier: `reduce` → `reduce`; proposed NVDA weight: 0.0% → 0.0% | Recommendation remained 0% NVDA / DO NOT ADD NVDA | The prediction diverged from the result. Lowering terminal growth reduced the Gordon-growth terminal value, which reduced intrinsic value and worsened the valuation gap. The recommendation did not change because the DCF condition still failed and the AI modifier remained `reduce`. | **[post-run commit SHA added immediately after this result commit]** |
