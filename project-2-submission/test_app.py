"""Regression tests for the Meridian app; run with `python3 -m unittest -v`."""

import unittest

import app


class MeridianAppTests(unittest.TestCase):
    def setUp(self):
        _, self.means, self.vols, self.corr, _ = app.estimates(59)

    def test_positive_reserve_is_infeasible(self):
        self.assertIsNone(app.optimize(self.means, self.vols, self.corr, 0, 0, 0.03))

    def test_base_mechanics_candidate_and_weights(self):
        weights, gross, net, volatility = app.optimize(
            self.means, self.vols, self.corr, 0, 0, 0
        )
        self.assertEqual(weights, {"QQQ": 0.0, "SPY": 0.75, "NVDA": 0.0, "VOO": 0.25})
        self.assertAlmostEqual(sum(weights.values()), 1.0)
        self.assertAlmostEqual(gross, net)
        self.assertGreater(volatility, 0)

    def test_cost_reduces_net_but_not_gross_or_weights(self):
        base = app.optimize(self.means, self.vols, self.corr, 0, 0, 0)
        stressed = app.optimize(self.means, self.vols, self.corr, 25, 0, 0)
        self.assertEqual(base[0], stressed[0])
        self.assertAlmostEqual(base[1], stressed[1])
        self.assertAlmostEqual(base[2] - stressed[2], 0.0025)

    def test_driver_bounds_and_base_reset_are_visible(self):
        self.assertEqual(app.number({"cost": ["9999"]}, "cost", 0, 0, 500), 500)
        self.assertEqual(app.number({"reserve": ["-5"]}, "reserve", 3, 0, 20), 0)
        rendered = app.page({})
        self.assertIn("Reset to base", rendered)
        self.assertIn("reserve=3", rendered)


if __name__ == "__main__":
    unittest.main()
