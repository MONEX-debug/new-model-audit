import os
import sys
import unittest

sys.path.insert(
    0,
    os.path.join(os.path.dirname(__file__), "..", "skills",
                 "new-model-audit", "scripts"),
)

import model_audit  # noqa: E402


class ClaimTests(unittest.TestCase):
    def test_parse_claim(self):
        claim = model_audit.parse_claim("2x faster|official|https://x.test")
        self.assertEqual(claim["claim"], "2x faster")
        self.assertEqual(claim["type"], "official")

    def test_parse_claim_rejects_bad_type(self):
        with self.assertRaises(ValueError):
            model_audit.parse_claim("fast|rumour|https://x.test")

    def test_social_claims_start_unverified(self):
        ledger = model_audit.make_ledger(
            "Model X",
            [model_audit.parse_claim("beats all|social|https://x.test")],
            date="2026-12-24")
        self.assertIn("unverified (social only)", ledger)
        self.assertIn("Model X", ledger)

    def test_empty_ledger_still_renders(self):
        self.assertIn("no claims recorded",
                      model_audit.make_ledger("Model X", []))


class CompareTests(unittest.TestCase):
    def test_cost_comparison_math(self):
        result = model_audit.compare_cost(
            old_input_price=3, old_output_price=15,
            new_input_price=2, new_output_price=10,
            input_tokens_month=50_000_000,
            output_tokens_month=10_000_000)
        self.assertAlmostEqual(result["old_monthly"], 300.0)
        self.assertAlmostEqual(result["new_monthly"], 200.0)
        self.assertAlmostEqual(result["delta_monthly"], -100.0)
        self.assertAlmostEqual(result["delta_pct"], -33.333, places=2)

    def test_negative_inputs_raise(self):
        with self.assertRaises(ValueError):
            model_audit.compare_cost(-1, 15, 2, 10, 1000, 1000)


if __name__ == "__main__":
    unittest.main()
