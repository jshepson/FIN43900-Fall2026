# Validation and AI Use — Integrated Financial Analysis System

**AI disclosure:** This system uses a guarded generative-AI risk assessment to classify cited risk evidence; Codex also assisted with implementation and documentation. The analysis and the decision are mine. **Educational use only; not investment advice.**

## Boundary and data ledger

| Material input | Source | As-of / availability | Definition / use | Material risk |
|---|---|---|---|---|
| Starting FCFF, cash, debt, diluted shares | NVIDIA FY2026 10-K, documented in [prior DCF memo](../../assignments/week-03-dcf/NVIDIA_DCF.md) | FY ended 2026-01-25 | USD millions; DCF bridge | Filing facts do not forecast cash flow |
| Growth, WACC, terminal growth | Prior DCF analyst assumptions | 2026-09-10 | Five-year FCFF path; 10.0% WACC; 3.0% terminal growth | Assumptions dominate value |
| Reference price | Prior DCF memo | 2026-09-09 close, checked 2026-09-10 | $223.67 comparison price | Not live/current price |
| Issuer-cap design | [Project 2 Meridian app](../../project-2-submission/app.py) | Reused design only | 5% single-company-sleeve cap in this illustrative gate | The earlier all-equity classroom universe was inherited, not committee-selected; I exclude it from this calculation |
| AI risk packet | `data/ai_risk_assessment.json` | Frozen demonstration packet; must be replaced by preserved provider output before final submission | Structured modifier gates allocation | An LLM cannot verify facts or portfolio suitability |

## Validation register

| Claim/output | Test and expected result | Actual result | Disposition / evidence |
|---|---|---|---|
| DCF arithmetic | Known base answer should be $176.67/share | Pass within 2 decimals | `test_system.py:test_known_dcf_answer` |
| AI guard | Unsupported evidence ID must reject | Pass; `MADE-UP` raises `ValueError` | `test_system.py:test_ai_guard_rejects_unsupported_evidence` |
| Integration | Base DCF + `reduce` must transmit a 0% sleeve | Pass | `test_system.py:test_base_case_passes_corporate_result_to_zero_weight` |
| Cross-component contradiction | Favorable +25% DCF gap but `reduce` modifier must still block sleeve | Pass; 0% | `test_system.py:test_cross_component_contradiction_blocks_sleeve` |
| Mandate cap | Favorable +25% gap plus `hold` can permit no more than 5% | Pass; 5% exactly | `test_system.py:test_favorable_shared_inputs_allow_only_the_mandate_cap` |
| Invalid valuation input | Terminal growth ≥ WACC must not enter DCF | App restores base terminal growth; calculation function raises if called directly | `analysis.dcf_value_per_share` and UI guard |
| WACC sensitivity (ordinary run, not Locked Record) | Change WACC from 10.0% to 7.0%, holding terminal growth at 3.0% | Intrinsic value moved from $176.67 to $315.17; DCF gap moved from −21.01% to +40.91%; corporate action moved from DEFER to CONSIDER; proposed NVDA weight remained 0.0% because the displayed modifier remained `reduce` | [wacc-sensitivity-observation.md](wacc-sensitivity-observation.md) |
| Cold run | Stranger runs tests then `python3 app.py` with no package/API | Pass in local workspace; repeat from a clean environment before final submission | README command and `outputs/cold-run.md` |

## Load-bearing AI component

**Named location:** `ai_component.py`, `request_ai_assessment()`; validation guard: `validate_ai_assessment()`.

The AI task is to classify the material risk of a bounded evidence packet in short natural language. Deterministic code can enforce structure and citations but cannot perform that judgment/classification. The resulting `decision_modifier` is load-bearing because `analysis.investment_result()` permits a 5% sleeve only when the modifier is `hold` and the DCF gap is at least 20%.

### Manual fallback protocol (admissible if API access fails)

No Purdue credential is committed. The app is deliberately runnable with its manual fallback. Before final submission, I will either record the official Purdue GenAI Studio model/version/date after a successful guarded call, or preserve the complete manual protocol: the prompt, the raw output, the provider/model/version shown to me, the date, and my validation.

**Exact prompt:** the complete string returned by `ai_component.build_prompt()` (also visible in source). It supplies only DCF-1, DCF-2, PORT-1, and PORT-2 and requires exact JSON.

**Validated decision artifact used by the runnable app:** `data/ai_risk_assessment.json`. I manually corrected the provider outputs below into the app's limited schema; the app validates that final JSON before it can reach the allocation gate. I preserved the raw provider outputs rather than presenting the corrected JSON as a verbatim provider response.

**Challenge/correction completed:** Gemini returned four risks and unsupported category names `model_sensitivity` and `suitability`; the validator permits only one to three risks and its allowlist does not include those names. Purdue GenAI Studio returned unsupported category `governance` and described a DCF value below the reference price as “undervaluation,” which I did not accept as a supported interpretation. I rejected both raw responses for direct decision use. I retained only their bounded issues after manually correcting the final decision artifact into the accepted `valuation`, `growth`, and `liquidity` schema used by the app.

| Tool / model surface | Date | Material task | Exact output / prompt record | Independent check and disposition |
|---|---|---|---|---|
| Codex, model/version shown in my interface: not recorded | 2026-12-06 | Code and document organization | This chat/workspace | I reviewed code, ran tests, and revised unsupported claims; this tool did not determine the investment decision |
| Google Gemini; model/version not displayed or recorded | 2026-12-10, 7:18 PM local time | Bounded risk classification using the exact prompt above | [Raw Gemini output](ai-evidence/gemini-raw-output-2026-12-10.json) | Rejected for direct use: four risks exceed the 1–3 limit; `model_sensitivity` and `suitability` fail the category allowlist |
| Purdue GenAI Studio; model/version not displayed or recorded | 2026-12-10, 7:20 PM local time | Same bounded risk classification prompt | [Raw Purdue GenAI output](ai-evidence/purdue-genai-raw-output-2026-12-10.json) | Rejected for direct use: `governance` fails the category allowlist; I did not accept its “undervaluation” phrasing without support |

### Independent-system comparison and reflection

I ran the same exact prompt through two genuinely independent systems. Gemini returned `reduce`; Purdue GenAI Studio returned `review`. Neither raw output passed the validator, so neither directly determined the decision. I compared their modifiers, cited IDs, unsupported categories, number of risks, and unsupported interpretation. The manually corrected JSON in `data/ai_risk_assessment.json` is the only AI-derived artifact accepted by the app's guard.

AI did well at organizing the bounded evidence and identifying the DCF/reference-price relationship and issuer-cap constraint. It struggled with schema compliance and judgment: Gemini added more risks than permitted and invented category labels; Purdue GenAI Studio also invented a category and used the word “undervaluation” despite the base DCF value being below the reference price. The guard and my source review, not fluency, determine whether an output reaches the allocation gate.

## Locked Changed-Input Record

The record is [locked-changed-input-record.md](locked-changed-input-record.md). Its prediction field remains blank until I write it myself with AI off and commit it before the run. Filling or backdating it would defeat the required control.

## Limits, monitoring, and escalation

The system is educational and does not establish a security's fair value, a trade recommendation, live prices, complete portfolio feasibility, or AI factual reliability. I will refresh filing inputs and reference price at the next earnings report, rerun all tests, and revalidate every AI citation. I will stop/escalate if any guard rejects output, if the DCF discount falls below 20% during a proposed allocation, if a risk modifier is not `hold`, if any sleeve exceeds 5%, or if the actual mandate/universe is not documented.
