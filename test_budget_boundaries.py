import unittest
from src.agents import budget_agent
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

    def test_budget_agent_rejects_out_of_range_and_non_integer_inputs(self):
        invalid = ((0, 1), (4, 1), (True, 1), (1.5, 1),
                   (1, 0), (1, 13), (1, False), (1, 2.5))
        for args in invalid:
            with self.subTest(args=args), self.assertRaises(ValueError):
                budget_agent(*args)

    def test_budget_agent_accepts_supported_boundaries(self):
        self.assertEqual(
            budget_agent(1, 1),
            {"rooms": 0, "meals": 500, "local travel": 300},
        )
        self.assertEqual(
            budget_agent(3, 12),
            {"rooms": 16800, "meals": 18000, "local travel": 10800},
        )
