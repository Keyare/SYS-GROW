import unittest
from tools.baseline_check import load_rows, ratios
from decimal import Decimal

class BaselineTests(unittest.TestCase):
    def test_snapshot(self):
        rows=load_rows("research/data/R001-baseline-2026-12-11.csv")
        self.assertEqual(len(rows),15)
        self.assertEqual(sum(r["evidence"]=="missing" for r in rows),3)
        self.assertEqual(ratios(rows)["single_tx_sample_pct"],Decimal(100))
        self.assertEqual(ratios(rows)["enabled_node_pct"].quantize(Decimal("0.01")),Decimal("68.25"))
