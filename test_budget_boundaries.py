import unittest
from src.orchestrator import plan


class BudgetBoundaryTests(unittest.TestCase):
    def test_exact_essentials_for_odd_group(self):
        result = plan("jaipur", 2, 3, 7600, "history")
        self.assertEqual(result["costs_INR"]["rooms"], 2800)
        self.assertEqual(result["costs_INR"]["admissions"], 0)
        self.assertEqual(result["remaining_INR"], 0)
        self.assertEqual(result["total_INR"], 7600)

    def test_one_rupee_below_essentials(self):
        with self.assertRaisesRegex(ValueError, "INR 1 for essentials"):
            plan("jaipur", 2, 3, 7599)

    def test_group_admission_threshold(self):
        below = plan("indore", 1, 3, 2699, "history")
        exact = plan("indore", 1, 3, 2700, "history")
        self.assertEqual(below["costs_INR"]["admissions"], 0)
        self.assertEqual(exact["costs_INR"]["admissions"], 300)
        self.assertEqual(exact["remaining_INR"], 0)

    def test_reject_boolean_numeric_inputs(self):
        for args in [(True, 1, 2000), (1, True, 2000), (1, 1, True)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                plan("indore", *args)
