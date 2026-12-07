# Validation and AI Use — Integrated Financial Analysis System

**AI disclosure:** This system uses a guarded generative-AI risk assessment to classify cited risk evidence; Codex also assisted with implementation and documentation. The analysis and the decision are mine. **Educational use only; not investment advice.**

## Boundary and data ledger

| Material input | Source | As-of / availability | Definition / use | Material risk |
|---|---|---|---|---|
| Starting FCFF, cash, debt, diluted shares | NVIDIA FY2026 10-K, documented in [prior DCF memo](../../assignments/week-03-dcf/NVIDIA_DCF.md) | FY ended 2026-01-25 | USD millions; DCF bridge | Filing facts do not forecast cash flow |
| Growth, WACC, terminal growth | Prior DCF analyst assumptions | 2026-09-10 | Five-year FCFF path; 10.0% WACC; 3.0% terminal growth | Assumptions dominate value |
| Reference price | Prior DCF memo | 2026-09-09 close, checked 2026-09-10 | $223.67 comparison price | Not live/current price |
| Issuer cap and reserve limitation | [Project 2 Meridian app](../../project-2-submission/app.py) | Frozen 2026-10-01 research set | 5% single-company sleeve cap; prior universe lacks eligible reserve sleeve | Not a complete investable universe |
| AI risk packet | `data/ai_risk_assessment.json` | Reviewed 2026-12-06 | Structured modifier gates allocation | LLM cannot verify facts |

## Validation register

| Claim/output | Test and expected result | Actual result | Disposition / evidence |
|---|---|---|---|
| DCF arithmetic | Known base answer should be $176.67/share | Pass within 2 decimals | `test_system.py:test_known_dcf_answer` |
| AI guard | Unsupported evidence ID must reject | Pass; `MADE-UP` raises `ValueError` | `test_system.py:test_ai_guard_rejects_unsupported_evidence` |
| Integration | Base DCF + `reduce` must transmit a 0% sleeve | Pass | `test_system.py:test_base_case_passes_corporate_result_to_zero_weight` |
| Cross-component contradiction | Favorable +25% DCF gap but `reduce` modifier must still block sleeve | Pass; 0% | `test_system.py:test_cross_component_contradiction_blocks_sleeve` |
| Mandate cap | Favorable +25% gap plus `hold` can permit no more than 5% | Pass; 5% exactly | `test_system.py:test_favorable_shared_inputs_allow_only_the_mandate_cap` |
| Invalid valuation input | Terminal growth ≥ WACC must not enter DCF | App restores base terminal growth; calculation function raises if called directly | `analysis.dcf_value_per_share` and UI guard |
| Cold run | Stranger runs tests then `python3 app.py` with no package/API | Pending final logged clean-machine run | README command and `outputs/cold-run.md` |

## Load-bearing AI component

**Named location:** `ai_component.py`, `request_ai_assessment()`; validation guard: `validate_ai_assessment()`.

The AI task is to classify the material risk of a bounded evidence packet in short natural language. Deterministic code can enforce structure and citations but cannot perform that judgment/classification. The resulting `decision_modifier` is load-bearing because `analysis.investment_result()` permits a 5% sleeve only when the modifier is `hold` and the DCF gap is at least 20%.

### Manual fallback protocol (admissible if API access fails)

No Purdue credential is committed. The app is deliberately runnable with its manual fallback. Before final submission, either record the official Purdue GenAI Studio model/version/date in the AI-use table below after a successful guarded call, or retain this exact protocol and the pasted response.

**Exact prompt:** the complete string returned by `ai_component.build_prompt()` (also visible in source). It supplies only DCF-1, DCF-2, PORT-1, and PORT-2 and requires exact JSON.

**Pasted output used:** the exact JSON in `data/ai_risk_assessment.json`.

**Challenge/correction:** an initial draft output stated that NVIDIA faced “near-term debt refinancing pressure.” It was rejected—not merely edited—because no supplied evidence ID supports that claim and the prior DCF source reports cash materially above debt. The corrected fallback removes it, cites only supplied IDs, and passes `validate_ai_assessment()`. This correction changed the evidence wording but not the base `reduce` modifier or 0% allocation.

| Tool / model surface | Date | Material task | Independent check | Disposition |
|---|---|---|---|---|
| Manual fallback protocol; model/version must be entered if a live provider run is used | 2026-12-06 | Classify bounded risk evidence | Exact-key JSON schema, approved vocabulary, length caps, cited-ID allowlist, human source review | Corrected then accepted as credential-free fallback |
| Codex | 2026-12-06 | Code and document organization | Read code, run tests, reconcile outputs with source records | Used with human responsibility retained |

## Locked Changed-Input Record

The record is [locked-changed-input-record.md](locked-changed-input-record.md). Its prediction field is intentionally blank until the student writes it with AI off and commits it before the run. Filling or backdating it here would defeat the required control.

## Limits, monitoring, and escalation

The system is educational and does not establish a security's fair value, a trade recommendation, live prices, complete portfolio feasibility, or AI factual reliability. Refresh filing inputs and reference price at the next earnings report; rerun all tests and revalidate each AI citation. Escalate/stop if any guard rejects output, if the DCF discount falls below 20% during a proposed allocation, if a risk modifier is not `hold`, or if any sleeve exceeds 5%.
