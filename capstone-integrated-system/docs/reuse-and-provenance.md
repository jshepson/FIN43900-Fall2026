# Reuse and Provenance

This capstone repairs and connects two prior course systems rather than creating a third independent system.

| Prior work | Reused element | Capstone change |
|---|---|---|
| [NVIDIA DCF](../../assignments/week-03-dcf/NVIDIA_DCF.md) and [`dcf.py`](../../dcf.py) | Five-year FCFF DCF, enterprise-to-equity bridge, source boundary, sensitivity logic | Refactored into `analysis.dcf_value_per_share()` and converted the DCF discount into an allocation gate |
| [Meridian Project 2 app](../../project-2-submission/app.py) | Mandate-first decision, 5% issuer cap, reserve-universe limitation, frozen-data discipline | Replaced standalone portfolio candidate with a corporate-input-driven NVDA sleeve decision |
| [Meridian validation record](../../project-2-submission/docs/validation-and-ai-use.md) | Stress/test documentation pattern | Added strict AI schema/citation guard and a corporate-investment contradiction test |

The capstone's material transfer is visible in `analysis.investment_result()`: the DCF gap and AI modifier are inputs; the output is a capped portfolio weight. Therefore a change in the corporate component can change the investment action, while the investment mandate can independently stop the action.
