import unittest
from evaluate_proxy import load_records, metrics, pair_disagreement, proxy_rule, reference_rule, ratio


class SyntheticProxyTests(unittest.TestCase):
    def setUp(self):
        self.records = load_records()

    def group(self, group):
        return [r for r in self.records if r["access_group"] == group]

    def test_fixture_pairs_balanced(self):
        self.assertEqual(len(self.records), 16)
        for g in ("A", "B"):
            self.assertEqual(len(self.group(g)), 8)
            self.assertEqual(sum(r["reference_need"] for r in self.group(g)), 4)

    def test_proxy_confusion_matrices(self):
        a, b = metrics(self.group("A"), proxy_rule), metrics(self.group("B"), proxy_rule)
        self.assertEqual((a["tp"], a["fp"], a["tn"], a["fn"]), (4, 1, 3, 0))
        self.assertEqual((b["tp"], b["fp"], b["tn"], b["fn"]), (1, 0, 4, 3))
        self.assertAlmostEqual(a["recall"] - b["recall"], .75)

    def test_reference_oracle(self):
        for g in ("A", "B"):
            m = metrics(self.group(g), reference_rule)
            self.assertEqual((m["tp"], m["fp"], m["tn"], m["fn"]), (4, 0, 4, 0))

    def test_matched_pair_disagreement(self):
        self.assertEqual(pair_disagreement(self.records, proxy_rule), (4, 8))
        self.assertEqual(pair_disagreement(self.records, reference_rule), (0, 8))

    def test_threshold_boundary(self):
        self.assertEqual(proxy_rule({"spending_units": 60}), 1)
        self.assertEqual(proxy_rule({"spending_units": 59}), 0)

    def test_zero_denominator(self):
        self.assertIsNone(ratio(0, 0))
        self.assertIsNone(metrics([], proxy_rule)["recall"])


if __name__ == "__main__":
    unittest.main()
