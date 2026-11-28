import unittest

from workflows import net, state


class WorkflowRegressionTests(unittest.TestCase):
    def test_net_counts_distinct_equal_refunds_and_skips_a_retry(self):
        events = [("sale", 100), ("r1", -15), ("r2", -15), ("r1", -15)]

        self.assertEqual(net(events), 70)

    def test_net_empty_returns_zero(self):
        self.assertEqual(net([]), 0)

    def test_refund_boundaries(self):
        cases = [
            (-1, "invalid"),
            (0, "captured"),
            (1, "partial"),
            (2, "refunded"),
            (3, "invalid"),
        ]
        for refund, expected in cases:
            with self.subTest(refund=refund):
                self.assertEqual(state(2, refund), expected)

    def test_capture_keyword_is_supported(self):
        self.assertEqual(state(capture=5, refund=5), "refunded")
