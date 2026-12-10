# Decision Memo — Integrated Financial Analysis System

**AI disclosure:** This system uses a guarded generative-AI risk assessment to classify cited risk evidence; Codex also assisted with implementation and documentation. The analysis and the decision are mine. **Educational use only; not investment advice.**

## Committee ask

For an illustrative diversified-portfolio committee, **defer an incremental NVDA purchase and set the proposed NVDA sleeve to 0.0% today.** Also **revise, rather than approve, this system for decision use.** I can use it as a transparent pilot after the upgrades below; it should not independently authorize a trade.

## Evidence and integrated result

The corporate-finance input is the NVIDIA five-year FCFF DCF first built in the Week 3 DCF assignment. Its base value is **$176.67 per diluted share**, versus a **$223.67** reference price (September 10, 2026 boundary), a **−21.01%** valuation gap. The investment component carries that result into a mandate gate: the portfolio permits at most a 5.0% single-company sleeve, and it requires a DCF gap of at least +20% before any sleeve can be proposed.

The system also sends a bounded evidence packet to a generative-AI risk classifier. The validated result is `reduce`, supported by the reference-price gap and the dependence of value on five-year FCFF growth assumptions. The packet also records a limitation: I inherited the earlier QQQ/SPY/NVDA/VOO all-equity classroom universe rather than choosing it for a committee mandate, so I exclude it from this capstone allocation calculation. The allocation gate requires both a +20% DCF gap and `hold`; either a failed valuation condition or a `review`/`reduce` modifier sets the proposed sleeve to zero. Thus the two components agree on 0.0% today.

## Conditions and reversal triggers

Reconsider a limited **0%–5%** NVDA sleeve only when all conditions hold: (1) a refreshed, reproducible DCF shows at least a 20% discount to the current reference price; (2) new operating evidence supports the FCFF path without a material deterioration in conversion, margins, or reinvestment; (3) the AI response passes its schema/evidence guard and is `hold`; and (4) I document the committee's actual mandate, investable universe, benchmark, net objective, and liquidity constraints before testing the full portfolio.

The recommendation reverses to a limited sleeve only under those conditions. It reverses from “revise” to “reject” if the AI guard fails, an output cites unsupported evidence, a proposed weight exceeds the 5% cap, or source/as-of records cannot be refreshed. A positive DCF margin alone is insufficient.

## Why revise the system

The system is transparent, runs without external dependencies, limits inputs, and has a cross-component test. It is not yet approvable for autonomous decision use. It cannot establish a live market price, forecast cash flows, validate an LLM's truth beyond cited evidence, or demonstrate portfolio suitability from the inherited four-ticker classroom universe. Before institutional reliance, I must record a live Purdue GenAI Studio run or a complete manual protocol, refreshed source evidence, and a comparison of two independent AI-system outputs. See [validation-and-ai-use.md](validation-and-ai-use.md) for tests, the manual fallback protocol, and limitations.
