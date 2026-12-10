# Reuse and Provenance

This capstone repairs and connects two prior course systems rather than creating a third independent system.

| Prior work | Reused element | Capstone change |
|---|---|---|
| [NVIDIA DCF](../../assignments/week-03-dcf/NVIDIA_DCF.md) and [`dcf.py`](../../dcf.py) | Five-year FCFF DCF, enterprise-to-equity bridge, source boundary, sensitivity logic | Refactored into `analysis.dcf_value_per_share()` and converted the DCF discount into an allocation gate |
| [Meridian Project 2 app](../../project-2-submission/app.py) | Mandate-first decision and 5% issuer-cap reasoning | Replaced the inherited all-equity universe with a narrow, illustrative issuer-sleeve gate; I do not use the old universe as proof of suitability |
| [Meridian validation record](../../project-2-submission/docs/validation-and-ai-use.md) | Stress/test documentation pattern | Added strict AI schema/citation guard and a corporate-investment contradiction test |

The capstone's material transfer is visible in `analysis.investment_result()`: the DCF gap and AI modifier are inputs; the output is a capped portfolio weight. Therefore a change in the corporate component can change the investment action, while the issuer cap and AI risk gate can independently stop the action. I treat the prior SPY/VOO window shift as an overlap issue to investigate, not as a stability result for this capstone.
