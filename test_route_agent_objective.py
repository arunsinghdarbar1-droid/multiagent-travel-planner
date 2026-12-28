import unittest

from src.agents import route_agent


class RouteAgentObjectiveTests(unittest.TestCase):
    def test_preferred_stops_outweigh_lower_admission_cost(self):
        selected = route_agent("indore", 1, "history", 200)

        self.assertEqual(
            {name for name, _, _ in selected},
            {"Rajwada", "Lal Bagh Palace"},
        )

    def test_mixed_interest_maximizes_stop_count_then_minimizes_fees(self):
        selected = route_agent("indore", 1, "mixed", 100)

        self.assertEqual(len(selected), 2)
        self.assertEqual(sum(fee for _, _, fee in selected), 0)

    def test_selection_is_deterministic_for_same_inputs(self):
        first = route_agent("jaipur", 1, "nature", 0)
        second = route_agent("jaipur", 1, "nature", 0)

        self.assertEqual(first, second)

    def test_city_and_interest_are_normalized(self):
        self.assertEqual(
            route_agent(" Indore ", 1, " HISTORY ", 200),
            route_agent("indore", 1, "history", 200),
        )

    def test_invalid_direct_agent_inputs_raise_actionable_value_error(self):
        invalid = (
            (None, 1, "mixed", 100),
            ("unknown", 1, "mixed", 100),
            ("indore", 1, "unknown", 100),
            ("indore", True, "mixed", 100),
            ("indore", 4, "mixed", 100),
            ("indore", 1, "mixed", -1),
            ("indore", 1, "mixed", 1.5),
        )
        for args in invalid:
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    route_agent(*args)


if __name__ == "__main__":
    unittest.main()
