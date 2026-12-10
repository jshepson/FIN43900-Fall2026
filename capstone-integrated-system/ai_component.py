"""Guarded generative-AI risk assessment component.

The live call is optional so a stranger can run the app with no credentials.
The application uses a frozen, manually captured assessment when no endpoint is
configured.  Both paths must pass the same schema and evidence-citation guard.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
FALLBACK_PATH = HERE / "data" / "ai_risk_assessment.json"
ALLOWED_MODIFIERS = {"hold", "review", "reduce"}
ALLOWED_CATEGORIES = {"growth", "valuation", "liquidity", "execution", "concentration"}
ALLOWED_EVIDENCE = {"DCF-1", "DCF-2", "PORT-1", "PORT-2"}


def build_prompt() -> str:
    return """You are a risk analyst. Use ONLY the evidence IDs below. Return JSON only:
{\"summary\": string <= 280 chars, \"decision_modifier\": \"hold|review|reduce\",
 \"material_risks\": [{\"category\": allowed category, \"claim\": string <= 180 chars,
 \"evidence_ids\": [allowed IDs]}]}
Evidence: DCF-1 = base DCF $176.67/share vs reference price $223.67 on 2026-09-10.
DCF-2 = value depends materially on five-year FCFF growth assumptions.
PORT-1 = mandate caps any single-company sleeve at 5%.
PORT-2 = the prior all-equity classroom universe was inherited, not selected by this committee; it is excluded from this capstone's allocation calculation and cannot establish portfolio suitability.
Do not invent facts, prices, dates, debt issues, or sources."""


def validate_ai_assessment(payload: object) -> dict:
    """Reject unstructured, unsupported, or unsafe AI output before decision use."""
    if not isinstance(payload, dict) or set(payload) != {"summary", "decision_modifier", "material_risks"}:
        raise ValueError("AI output must contain exactly summary, decision_modifier, and material_risks.")
    summary, modifier, risks = payload["summary"], payload["decision_modifier"], payload["material_risks"]
    if not isinstance(summary, str) or not summary.strip() or len(summary) > 280:
        raise ValueError("AI summary is missing or too long.")
    if modifier not in ALLOWED_MODIFIERS:
        raise ValueError("AI modifier is outside the allowed decision vocabulary.")
    if not isinstance(risks, list) or not 1 <= len(risks) <= 3:
        raise ValueError("AI must return one to three material risks.")
    for risk in risks:
        if not isinstance(risk, dict) or set(risk) != {"category", "claim", "evidence_ids"}:
            raise ValueError("Each AI risk must have category, claim, and evidence_ids only.")
        if risk["category"] not in ALLOWED_CATEGORIES or not isinstance(risk["claim"], str) or not risk["claim"].strip() or len(risk["claim"]) > 180:
            raise ValueError("AI risk category or claim is invalid.")
        if not isinstance(risk["evidence_ids"], list) or not risk["evidence_ids"] or not set(risk["evidence_ids"]) <= ALLOWED_EVIDENCE:
            raise ValueError("AI cited missing or unsupported evidence.")
    return payload


def load_validated_fallback() -> dict:
    """Load the documented manual-protocol assessment for credential-free runs."""
    return validate_ai_assessment(json.loads(FALLBACK_PATH.read_text(encoding="utf-8")))


def request_ai_assessment() -> dict:
    """Call an OpenAI-compatible endpoint when explicitly configured, then guard it."""
    endpoint, api_key, model = (os.getenv("GENAI_API_URL"), os.getenv("GENAI_API_KEY"), os.getenv("GENAI_MODEL"))
    if not all((endpoint, api_key, model)):
        return load_validated_fallback()
    request_body = json.dumps({"model": model, "messages": [{"role": "user", "content": build_prompt()}], "temperature": 0}).encode()
    request = Request(endpoint, data=request_body, headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"})
    with urlopen(request, timeout=20) as response:  # nosec B310: explicit user-configured academic endpoint
        response_body = json.loads(response.read().decode())
    content = response_body["choices"][0]["message"]["content"]
    return validate_ai_assessment(json.loads(content))
