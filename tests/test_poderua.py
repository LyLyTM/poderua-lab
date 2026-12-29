import unittest
from fractions import Fraction

import poderua_lab as P


class TestLatency(unittest.TestCase):
    def test_speedup_exact(self):
        self.assertEqual(P.latency_speedup(), Fraction(117, 22))
        self.assertEqual(P.latency_cut(), Fraction(95, 117))

    def test_episode_speedup(self):
        self.assertEqual(P.episode_speedup(), Fraction(41, 6))

    def test_implied_turns(self):
        self.assertEqual(P.implied_turns_per_success(), Fraction(30, 11))
        # Trước tăng tốc, cùng số lượt đó vẫn dưới 4,1s của VLA
        self.assertLess(P.implied_turns_per_success() * P.LATENCY_BEFORE,
                        P.EPISODE_VLA)

    def test_turn_budget_expands_by_speedup(self):
        ratio = P.turn_budget(P.LATENCY_AFTER) / P.turn_budget(P.LATENCY_BEFORE)
        self.assertEqual(ratio, P.latency_speedup())


class TestRetention(unittest.TestCase):
    def test_retention_exact(self):
        self.assertEqual(P.retention(), Fraction(587, 902))

    def test_failure_multiplier(self):
        self.assertEqual(P.failure_multiplier(), Fraction(59, 14))

    def test_baseline_threshold(self):
        # Baseline PRO=50% với LIBERO dưới ngưỡng thì retention cao hơn
        thr = P.baseline_retention_threshold()
        self.assertGreater(thr, Fraction(3, 4))
        self.assertLess(thr, Fraction(4, 5))
        self.assertGreater(Fraction(1, 2) / Fraction(7, 10), P.retention())


class TestRoboDojo(unittest.TestCase):
    def test_ratio_and_majority_failure(self):
        self.assertEqual(P.ROBODOJO / P.ROBODOJO_PI, Fraction(301, 69))
        self.assertGreater(1 - P.ROBODOJO, Fraction(1, 2))
        self.assertGreater(1 - P.ROBODOJO_PI, Fraction(1, 2))


class TestDenominators(unittest.TestCase):
    def test_franka_smallest(self):
        self.assertEqual(P.smallest_denominators(844)[0], (27, 32))

    def test_libero_smallest(self):
        self.assertEqual(P.smallest_denominators(902)[0], (37, 41))

    def test_wilson_franka_wide(self):
        lo, hi = P.wilson(27, 32)
        self.assertLess(lo, 0.70)
        self.assertGreater(hi, 0.92)


class TestStructure(unittest.TestCase):
    def test_primitive_compositions(self):
        self.assertEqual(P.primitive_compositions(), 28)

    def test_expected_time_ordering(self):
        self.assertLess(P.expected_time_per_success(P.LIBERO),
                        P.expected_time_per_success(P.ROBODOJO))


if __name__ == "__main__":
    unittest.main()
