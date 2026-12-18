import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class CLINormalizationTests(unittest.TestCase):
    def run_cli(self, city, interest):
        return subprocess.run(
            [sys.executable, "app.py", city, "--interest", interest,
             "--budget", "20000", "--json"],
            cwd=ROOT, capture_output=True, text=True, timeout=15,
        )

    def test_normalized_inputs_match_canonical_output(self):
        canonical = self.run_cli("indore", "history")
        normalized = self.run_cli(" INDORE ", " HISTORY ")
        self.assertEqual(canonical.returncode, 0, canonical.stderr)
        self.assertEqual(normalized.returncode, 0, normalized.stderr)
        self.assertEqual(normalized.stdout, canonical.stdout)

    def test_invalid_interest_still_rejected(self):
        result = self.run_cli("indore", " invalid ")
        self.assertEqual(result.returncode, 2)
        self.assertIn("invalid choice", result.stderr)


if __name__ == "__main__":
    unittest.main()
