"""Integrated corporate valuation and investment-allocation decision engine.

I reuse the cash-flow valuation structure from my NVIDIA DCF work and the
issuer-cap control from my Meridian Project 2 work. The prior all-equity
classroom universe is not used to calculate this capstone allocation: it was
inherited, not selected by this committee, and cannot prove suitability.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ValuationInputs:
    starting_fcff_millions: float = 96895.847
    growth_rates: tuple[float, ...] = (0.70, 0.40, 0.25, 0.15, 0.08)
    wacc: float = 0.10
    terminal_growth: float = 0.03
    cash_millions: float = 62556.0
    debt_millions: float = 8468.0
    diluted_shares_millions: float = 24514.0
    reference_price: float = 223.67


def dcf_value_per_share(inputs: ValuationInputs) -> float:
    """Calculate a five-year FCFF DCF value per diluted share."""
    if inputs.terminal_growth >= inputs.wacc:
        raise ValueError("Terminal growth must be strictly less than WACC.")
    if inputs.diluted_shares_millions <= 0 or inputs.starting_fcff_millions <= 0:
        raise ValueError("FCFF and diluted shares must be positive.")
    fcff = inputs.starting_fcff_millions
    pv_explicit = 0.0
    for year, growth in enumerate(inputs.growth_rates, start=1):
        if growth <= -1:
            raise ValueError("Growth cannot be -100% or below.")
        fcff *= 1 + growth
        pv_explicit += fcff / ((1 + inputs.wacc) ** year)
    terminal_value = fcff * (1 + inputs.terminal_growth) / (inputs.wacc - inputs.terminal_growth)
    enterprise_value = pv_explicit + terminal_value / ((1 + inputs.wacc) ** len(inputs.growth_rates))
    return (enterprise_value + inputs.cash_millions - inputs.debt_millions) / inputs.diluted_shares_millions


def corporate_result(inputs: ValuationInputs) -> dict[str, float | str]:
    value = dcf_value_per_share(inputs)
    discount = value / inputs.reference_price - 1
    return {
        "intrinsic_value_per_share": round(value, 2),
        "reference_price": inputs.reference_price,
        "valuation_gap_percent": round(discount * 100, 2),
        "corporate_action": "DEFER" if discount < 0 else "CONSIDER",
    }


def investment_result(corporate: dict[str, Any], ai: dict[str, Any]) -> dict[str, Any]:
    """Translate corporate valuation plus validated AI risk flag into a mandate action.

    This is the material cross-component link: a 5% issuer sleeve is eligible
    only when the DCF reports at least 20% discount *and* AI does not identify a
    reduce/review condition.  The portfolio work's 5% issuer cap remains a hard
    ceiling rather than an optimizer preference.
    """
    gap = float(corporate["valuation_gap_percent"])
    modifier = ai["decision_modifier"]
    eligible = gap >= 20 and modifier == "hold"
    proposed_weight = 0.05 if eligible else 0.0
    reasons = []
    if gap < 20:
        reasons.append("DCF discount is below the required 20% margin of safety.")
    if modifier != "hold":
        reasons.append(f"Validated AI risk modifier is '{modifier}', not 'hold'.")
    if not reasons:
        reasons.append("Both the valuation and validated-risk conditions clear the sleeve gate.")
    return {
        "mandate": "Illustrative diversified-portfolio issuer-sleeve policy: 5% maximum single-company sleeve; long-only.",
        "max_issuer_weight_percent": 5.0,
        "proposed_nvda_weight_percent": proposed_weight * 100,
        "allocation_action": "DO NOT ADD NVDA" if proposed_weight == 0 else "ALLOW UP TO 5% NVDA",
        "reasons": reasons,
        "cross_component_rule": "DCF gap >= 20% and AI modifier = hold are both required for a 5% sleeve.",
    }


def decision_bundle(inputs: ValuationInputs, ai: dict[str, Any]) -> dict[str, Any]:
    corporate = corporate_result(inputs)
    investment = investment_result(corporate, ai)
    system_status = "REVISE FOR DECISION USE"
    return {
        "as_of": "2026-09-10 valuation; 2026-10-01 frozen portfolio prices; AI fallback reviewed 2026-12-06",
        "corporate": corporate,
        "ai_risk_assessment": ai,
        "investment": investment,
        "committee_recommendation": {
            "action": "Defer an incremental NVDA purchase; keep proposed NVDA weight at 0.0%.",
            "conditions": "Reconsider only if the DCF gap is at least 20%, validated risks are hold-level, and the committee separately verifies portfolio suitability.",
            "system_disposition": system_status,
            "why_system_is_not_approved": "The frozen AI fallback supports a guarded pilot workflow, but a live provider run, current market input refresh, and a committee-defined portfolio mandate and universe remain outstanding.",
            "reversal_trigger": "Approve a limited 0%–5% sleeve only after all three stated conditions are evidenced; reject the system if its AI JSON guard fails or it recommends a weight above 5%.",
        },
    }
