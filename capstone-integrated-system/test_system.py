"""Regression tests for the integrated capstone system."""
import json
import unittest

from ai_component import load_validated_fallback, validate_ai_assessment
from analysis import ValuationInputs, corporate_result, decision_bundle, dcf_value_per_share, investment_result


class IntegratedSystemTests(unittest.TestCase):
    def test_known_dcf_answer(self):
        self.assertAlmostEqual(dcf_value_per_share(ValuationInputs()), 176.67, places=2)

    def test_ai_guard_rejects_unsupported_evidence(self):
        bad = {"summary": "Unsupported.", "decision_modifier": "hold", "material_risks": [{"category": "growth", "claim": "Claim.", "evidence_ids": ["MADE-UP"]}]}
        with self.assertRaises(ValueError):
            validate_ai_assessment(bad)

    def test_base_case_passes_corporate_result_to_zero_weight(self):
        result = decision_bundle(ValuationInputs(), load_validated_fallback())
        self.assertEqual(result["corporate"]["corporate_action"], "DEFER")
        self.assertEqual(result["investment"]["proposed_nvda_weight_percent"], 0.0)
        self.assertEqual(result["investment"]["allocation_action"], "DO NOT ADD NVDA")

    def test_cross_component_contradiction_blocks_sleeve(self):
        # A hypothetical 20% DCF discount alone is insufficient if AI says reduce.
        corporate = {"valuation_gap_percent": 25.0}
        blocked = investment_result(corporate, load_validated_fallback())
        self.assertEqual(blocked["proposed_nvda_weight_percent"], 0.0)

    def test_favorable_shared_inputs_allow_only_the_mandate_cap(self):
        corporate = {"valuation_gap_percent": 25.0}
        ai = {"summary": "All clear.", "decision_modifier": "hold", "material_risks": [{"category": "valuation", "claim": "Reviewed DCF.", "evidence_ids": ["DCF-1"]}]}
        allowed = investment_result(corporate, validate_ai_assessment(ai))
        self.assertEqual(allowed["proposed_nvda_weight_percent"], 5.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
