import unittest

from workflows import net


class WorkflowRegressionTests(unittest.TestCase):
    def test_net_counts_distinct_equal_refunds_and_skips_a_retry(self):
        events = [("sale", 100), ("r1", -15), ("r2", -15), ("r1", -15)]

        self.assertEqual(net(events), 70)

    def test_net_empty_returns_zero(self):
        self.assertEqual(net([]), 0)
