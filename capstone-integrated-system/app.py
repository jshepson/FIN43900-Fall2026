"""Capstone web app. Run: python3 app.py, then open http://127.0.0.1:8000."""
from __future__ import annotations

import html
import json
from urllib.parse import parse_qs
from wsgiref.simple_server import make_server

from ai_component import request_ai_assessment
from analysis import ValuationInputs, decision_bundle


def number(query: dict, key: str, default: float, lower: float, upper: float) -> float:
    try:
        return min(max(float(query.get(key, [default])[0]), lower), upper)
    except (TypeError, ValueError):
        return default


def run(query: dict) -> dict:
    wacc = number(query, "wacc", 10, 7, 15) / 100
    terminal_growth = number(query, "terminal_growth", 3, 0, 5) / 100
    if terminal_growth >= wacc:
        terminal_growth = 3 / 100
    inputs = ValuationInputs(wacc=wacc, terminal_growth=terminal_growth)
    return decision_bundle(inputs, request_ai_assessment())


def page(query: dict) -> str:
    result = run(query)
    corporate, investment, committee = result["corporate"], result["investment"], result["committee_recommendation"]
    risks = "".join(f"<li><strong>{html.escape(item['category'])}:</strong> {html.escape(item['claim'])} ({', '.join(item['evidence_ids'])})</li>" for item in result["ai_risk_assessment"]["material_risks"])
    reasons = "".join(f"<li>{html.escape(reason)}</li>" for reason in investment["reasons"])
    raw = html.escape(json.dumps(result, indent=2))
    return f"""<!doctype html><html><head><meta charset='utf-8'><title>Integrated Financial Analysis System</title>
<style>body{{font:16px system-ui,sans-serif;max-width:1000px;margin:2rem auto;padding:0 1rem;color:#172033}}.decision{{background:#fff1f0;border-left:6px solid #b42318;padding:1rem}}.card{{background:#f4f7fb;padding:1rem;margin:1rem 0;border-radius:8px}}table{{border-collapse:collapse;width:100%}}th,td{{text-align:left;padding:.6rem;border:1px solid #cbd5e1}}input{{width:5rem}}pre{{overflow:auto;background:#111827;color:#e5e7eb;padding:1rem}}</style></head><body>
<h1>Integrated Financial Analysis System</h1><p><strong>AI disclosure:</strong> A guarded GenAI risk assessment is used to classify only cited evidence; the analysis and decision are the student's responsibility. Educational use only; not investment advice.</p>
<p>As-of boundary: {html.escape(result['as_of'])}. Frozen inputs; no live market-data download.</p>
<div class='decision'><strong>Committee action:</strong> {html.escape(committee['action'])}<br><strong>System recommendation:</strong> {html.escape(committee['system_disposition'])}</div>
<form class='card' method='get'><strong>Bounded valuation stress</strong><br><label>WACC (%) <input name='wacc' type='number' min='7' max='15' step='0.25' value='{number(query, 'wacc', 10, 7, 15):g}'></label> <label>Terminal growth (%) <input name='terminal_growth' type='number' min='0' max='5' step='0.25' value='{number(query, 'terminal_growth', 3, 0, 5):g}'></label> <button>Run</button> <a href='/'>Reset base</a><p>Guard: terminal growth must remain below WACC; app resets an invalid pairing to base terminal growth.</p></form>
<h2>Corporate-finance component: NVIDIA DCF</h2><table><tr><th>Base intrinsic value</th><th>Reference price</th><th>DCF gap</th><th>Corporate action</th></tr><tr><td>${corporate['intrinsic_value_per_share']:.2f}</td><td>${corporate['reference_price']:.2f}</td><td>{corporate['valuation_gap_percent']:.2f}%</td><td>{corporate['corporate_action']}</td></tr></table>
<h2>Investment component: mandate allocation gate</h2><table><tr><th>Mandate cap</th><th>Proposed NVDA weight</th><th>Allocation action</th></tr><tr><td>{investment['max_issuer_weight_percent']:.1f}%</td><td>{investment['proposed_nvda_weight_percent']:.1f}%</td><td>{investment['allocation_action']}</td></tr></table><p><strong>Shared-input rule:</strong> {html.escape(investment['cross_component_rule'])}</p><ul>{reasons}</ul>
<h2>Guarded generative-AI component</h2><p><strong>Risk modifier:</strong> {html.escape(result['ai_risk_assessment']['decision_modifier'])}. Output is accepted only when strict JSON, allowed categories, and allowed evidence IDs validate.</p><ul>{risks}</ul>
<div class='card'><h2>Conditions, limitations, and reversal trigger</h2><p><strong>Conditions:</strong> {html.escape(committee['conditions'])}</p><p><strong>Why revise:</strong> {html.escape(committee['why_system_is_not_approved'])}</p><p><strong>Reversal trigger:</strong> {html.escape(committee['reversal_trigger'])}</p></div>
<h2>Visible executed output</h2><pre>{raw}</pre><footer>See README and docs for sources, validation, AI manual protocol, and submission materials.</footer></body></html>"""


def application(environ, start_response):
    body = page(parse_qs(environ.get("QUERY_STRING", ""))).encode()
    start_response("200 OK", [("Content-Type", "text/html; charset=utf-8"), ("Content-Length", str(len(body)))])
    return [body]


if __name__ == "__main__":
    print("Serving at http://127.0.0.1:8000 — press Ctrl+C to stop.")
    with make_server("127.0.0.1", 8000, application) as server:
        server.serve_forever()
