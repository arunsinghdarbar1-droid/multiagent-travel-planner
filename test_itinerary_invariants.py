import unittest
from src.agents import CITIES, budget_agent
from src.orchestrator import plan


class ItineraryInvariantTests(unittest.TestCase):
    def test_accounting_and_capacity_across_supported_inputs(self):
        for city, catalog in CITIES.items():
            fees = {name: fee for name, _, fee in catalog}
            for days in range(1, 4):
                for people in (1, 2, 3, 12):
                    essentials = sum(budget_agent(days, people).values())
                    for interest in ("mixed", "food", "history", "nature"):
                        for extra in (0, 99 * people, 400 * people, 2000 * people):
                            budget = essentials + extra
                            with self.subTest(city=city, days=days, people=people,
                                              interest=interest, extra=extra):
                                result = plan(city, days, people, budget, interest)
                                self.assertEqual(len(result["days"]), days)
                                self.assertTrue(all(len(day) <= 2 for day in result["days"]))
                                stops = [stop for day in result["days"] for stop in day]
                                names = [stop["activity"] for stop in stops]
                                self.assertEqual(len(names), len(set(names)))
                                for stop in stops:
                                    self.assertEqual(stop["group_INR"],
                                                     fees[stop["activity"]] * people)
                                admissions = sum(stop["group_INR"] for stop in stops)
                                self.assertEqual(result["costs_INR"]["admissions"], admissions)
                                self.assertEqual(result["total_INR"], essentials + admissions)
                                self.assertEqual(result["total_INR"],
                                                 sum(result["costs_INR"].values()))
                                self.assertEqual(result["total_INR"] + result["remaining_INR"], budget)
                                self.assertGreaterEqual(result["remaining_INR"], 0)
