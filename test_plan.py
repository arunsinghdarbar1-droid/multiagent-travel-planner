import unittest
from src.agents import CITIES, budget_agent
from src.orchestrator import plan


class Tests(unittest.TestCase):
    def test_budget_grid(self):
        for city in CITIES:
            for days in (1, 2, 3):
                for people in (1, 2, 3, 12):
                    base = sum(budget_agent(days, people).values())
                    for spare in (0, 199, 500, 10000):
                        result = plan(city, days, people, base + spare)
                        stops = [s for day in result["days"] for s in day]
                        self.assertEqual(len(result["days"]), days)
                        self.assertEqual(len(stops), len({s["activity"] for s in stops}))
                        self.assertEqual(sum(s["group_INR"] for s in stops),
                                         result["costs_INR"]["admissions"])
                        self.assertGreaterEqual(result["remaining_INR"], 0)
                        self.assertEqual(result["remaining_INR"] + result["total_INR"], base + spare)

    def test_priority(self):
        self.assertIn("Rajwada", [s["activity"] for s in plan("Indore", 1, 1, 900, "history")["days"][0]])

    def test_shortfall(self):
        with self.assertRaisesRegex(ValueError, "INR 100"):
            plan("indore", 2, 2, 4500)

    def test_invalid(self):
        for params in [("unknown", 1, 1, 2000), ("jaipur", 4, 1, 2000), ("udaipur", 1, 0, 800)]:
            with self.assertRaises(ValueError):
                plan(*params)
