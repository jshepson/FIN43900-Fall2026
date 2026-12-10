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

**Fallback output used for the runnable demonstration:** the exact JSON in `data/ai_risk_assessment.json`. It is a structured demonstration fallback, not proof that a particular external provider was called. I will replace it with the preserved output from my actual provider/manual run before claiming the AI-evidence requirement is complete.

**Required challenge/correction:** I will preserve one actual provider output that makes an unsupported claim or fails the guard. I will record why I rejected or corrected it, then save the corrected output and the validation result. I will not claim this was done until the evidence is in the repository.

| Tool / model surface | Date | Material task | Exact output / prompt record | Independent check and disposition |
|---|---|---|---|---|
| Codex, model/version shown in my interface: **[I will enter before final submission]** | 2026-12-06 | Code and document organization | Prompt/response location: **[I will enter]** | I reviewed code, ran tests, and revised unsupported claims; this tool did not determine the investment decision |
| Independent system 1: **[provider/model/version]** | **[date]** | Bounded risk classification | **[link to saved prompt and raw output]** | **[my validation and keep/change/reject decision]** |
| Independent system 2: **[provider/model/version]** | **[date]** | Same bounded risk classification | **[link to saved prompt and raw output]** | **[my validation and keep/change/reject decision]** |

### Independent-system comparison and reflection

Before final submission, I will run the same exact prompt through two genuinely independent systems, save both raw outputs, and compare: (1) modifier, (2) every cited evidence ID, (3) unsupported claims, and (4) whether the validator accepts each output. I will state which, if either, I used. I will not label two drafts from the same provider as independent systems.

My reflection will state what AI did well—for example, concise organization of bounded evidence—and where it struggled—for example, unsupported inferences, vague claims, or failure to follow the required JSON structure. The guard and my source review, not fluency, determine whether an output reaches the allocation gate.

## Locked Changed-Input Record

The record is [locked-changed-input-record.md](locked-changed-input-record.md). Its prediction field remains blank until I write it myself with AI off and commit it before the run. Filling or backdating it would defeat the required control.

## Limits, monitoring, and escalation

The system is educational and does not establish a security's fair value, a trade recommendation, live prices, complete portfolio feasibility, or AI factual reliability. I will refresh filing inputs and reference price at the next earnings report, rerun all tests, and revalidate every AI citation. I will stop/escalate if any guard rejects output, if the DCF discount falls below 20% during a proposed allocation, if a risk modifier is not `hold`, if any sleeve exceeds 5%, or if the actual mandate/universe is not documented.
