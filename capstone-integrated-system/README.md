# Integrated Financial Analysis System

**AI disclosure:** This system uses a guarded generative-AI risk assessment to classify cited risk evidence; Codex also assisted with implementation and documentation. The analysis and the decision are mine. **Educational use only; not investment advice.**

## Committee recommendation

**Action:** Defer an incremental NVIDIA (NVDA) purchase and retain a proposed NVDA sleeve of **0.0%**. Reconsider only if the DCF shows at least a 20% discount to a refreshed reference price, the guarded AI risk result is `hold`, and I separately document that the committee's actual portfolio mandate and investable universe permit the sleeve.

**System disposition:** **Revise for decision use.** The calculation and guards are usable as a controlled pilot, but the system cannot establish a current price, forecast accuracy, or full portfolio feasibility from the frozen classroom universe.

## Start from a clean machine

Requirements: Python 3.10+ only. No package install, account, network connection, or API key is required for the base run.

```sh
cd capstone-integrated-system
python3 -m unittest -v
python3 app.py
```

Open <http://127.0.0.1:8000>. Press `Ctrl+C` to stop the server. The app displays the executed decision, material inputs, as-of boundary, DCF output, allocation decision, guarded AI result, and reversal triggers. Change only WACC and terminal growth within the displayed bounds; use **Reset base** to restore the 10.0% / 3.0% case.

To create a reproducible visible-output file:

```sh
python3 -c 'import json; from ai_component import load_validated_fallback; from analysis import ValuationInputs, decision_bundle; print(json.dumps(decision_bundle(ValuationInputs(), load_validated_fallback()), indent=2))' > outputs/visible_output.json
```

## What is integrated

The corporate component reuses the five-year FCFF DCF structure from [the NVIDIA DCF assignment](../assignments/week-03-dcf/NVIDIA_DCF.md) and its underlying [root calculation](../dcf.py). The investment component reuses the mandate-first, maximum-issuer-weight reasoning from [Project 2's Meridian app](../project-2-submission/app.py).

### Important Project 2 repair

I inherited the QQQ/SPY/NVDA/VOO all-equity classroom universe in Project 2; I did **not** choose it for a reserve mandate, and it cannot establish that a real committee portfolio is suitable. I do not use its historical price file, its SPY/VOO window shift, or its 6.5% classroom return floor in this capstone calculation. The capstone's investment decision is narrower and explicit: an illustrative, committee-defined portfolio may never exceed a 5% NVDA issuer sleeve, and this system proposes 0% unless the corporate valuation and guarded risk conditions both clear. A complete mandate, a justified investable universe, benchmark comparison, and net objective are separate approval requirements.

The link is load-bearing: `analysis.investment_result()` receives the corporate DCF gap plus `ai_component.request_ai_assessment()`'s validated modifier. It permits a 5% sleeve only when the DCF gap is at least 20% and the modifier is `hold`; otherwise it returns 0%. The base case is 0% because the DCF gap is negative and the AI modifier is `reduce`.

## AI component and guard

`ai_component.py`, function `request_ai_assessment()`, is the named AI component. It asks a model to turn bounded evidence into a concise risk classification—work ordinary calculation code cannot perform. `validate_ai_assessment()` rejects any response that is not exact JSON, uses an unapproved modifier/category, exceeds length limits, or cites evidence outside the four supplied IDs. The output is decision-relevant: its modifier gates the proposed portfolio sleeve.

The base app uses the validated manual-protocol fallback at `data/ai_risk_assessment.json`, so it is runnable without credentials. Set the three variables in `.env.example` in an untracked local `.env` only after obtaining the official Purdue GenAI Studio endpoint/model details; a compatible endpoint replaces the fallback but must pass the identical guard. The exact manual prompt, output, correction, and validation are in [docs/validation-and-ai-use.md](docs/validation-and-ai-use.md).

## Contents

- `app.py` — standard-library local web app.
- `analysis.py` — DCF, cross-component transfer, allocation gate, and committee output.
- `ai_component.py` — optional live GenAI request, frozen fallback, and strict validator.
- `data/ai_risk_assessment.json` — validated fallback used in the base run.
- `test_system.py` — known-answer, AI-guard, and cross-component tests.
- `outputs/visible_output.json` — frozen executed base output.
- `docs/` — decision memo, source/validation/AI record, locked changed-input template, launch post, and reuse record.
- `transcripts/` — recording-ready scripts; replace the bracketed video URLs in the submission manifest after upload.

## Final submission evidence I must personally create

I will record the three face-on-camera videos, upload them as Unlisted/Public YouTube videos, enable and correct captions, check links while logged out, and enter their URLs/durations in `../capstone-submission-links/README.md`. Before using the Locked Changed-Input Record, I will write my own AI-off prediction, commit it, run the test, then append the result and commit it separately. I will also document two genuinely independent AI-system outputs and my comparison before claiming that requirement is complete.
