"""End-to-end tests for the public command-line interface."""
import contextlib
import io
import json
import sys
import unittest
from unittest.mock import patch

from app import main


class CliIntegrationTests(unittest.TestCase):
    def run_cli(self, arguments):
        output = io.StringIO()
        with patch.object(sys, "argv", ["app.py", *arguments]):
            with contextlib.redirect_stdout(output):
                main()
        return output.getvalue()

    def test_json_output_is_parseable_and_reconciles_budget(self):
        result = json.loads(self.run_cli([
            " Indore ", "--days", "2", "--people", "2",
            "--budget", "6000", "--interest", " HISTORY ", "--json",
        ]))
        self.assertEqual(result["city"], "Indore")
        self.assertEqual(len(result["days"]), 2)
        self.assertEqual(
            result["total_INR"] + result["remaining_INR"], 6000
        )
        self.assertEqual(
            sum(stop["group_INR"] for day in result["days"] for stop in day),
            result["costs_INR"]["admissions"],
        )

    def test_human_readable_output_includes_summary(self):
        output = self.run_cli(["Jaipur", "--budget", "5500", "--people", "2"])
        self.assertIn("Jaipur | Sample estimates in INR", output)
        self.assertIn("Total ", output)
        self.assertIn("Remaining ", output)

    def test_invalid_planning_constraints_exit_with_cli_error(self):
        with self.assertRaises(SystemExit) as raised:
            self.run_cli(["Indore", "--days", "4", "--budget", "6000"])
        self.assertEqual(raised.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
