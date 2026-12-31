import unittest

from src.agents import CITIES, route_agent


class RouteAgentTests(unittest.TestCase):
    def test_routes_respect_budget_and_daily_stop_capacity(self):
        for city in CITIES:
            for days in (1, 2, 3):
                for allowance in (0, 50, 100, 250, 1000):
                    with self.subTest(city=city, days=days, allowance=allowance):
                        route = route_agent(city, days, "mixed", allowance)
                        self.assertLessEqual(len(route), 2 * days)
                        self.assertLessEqual(sum(stop[2] for stop in route), allowance)

    def test_preferred_interest_is_prioritized_within_budget(self):
        route = route_agent("indore", 1, "history", 100)

        self.assertEqual(len(route), 2)
        self.assertEqual(sum(stop[1] == "history" for stop in route), 1)
        self.assertEqual(sum(stop[2] for stop in route), 100)

    def test_zero_budget_selects_only_free_stops(self):
        route = route_agent("indore", 1, "mixed", 0)

        self.assertEqual(len(route), 2)
        self.assertTrue(all(stop[2] == 0 for stop in route))

    def test_invalid_route_inputs_are_rejected(self):
        invalid_calls = (
            ("unknown", 1, "food", 100),
            ("indore", True, "food", 100),
            ("indore", 1, "food", -1),
            ("indore", 1.5, "food", 100),
        )
        for args in invalid_calls:
            with self.subTest(args=args), self.assertRaises(ValueError):
                route_agent(*args)


if __name__ == "__main__":
    unittest.main()
