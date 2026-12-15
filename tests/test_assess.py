import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1] / "tools"
HEADER = "ticket,arm,requested_met,regression,constraints_met,assisted,review_minutes\n"
BASELINE = "one,baseline,yes,no,yes,no,0\n"


class AssessmentTests(unittest.TestCase):
    def assess(self, data):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "trial.csv"
            path.write_text(data, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(TOOLS / "assess.py"), str(path)],
                cwd=directory, text=True, capture_output=True,
            )

    def test_documented_trial(self):
        guide = (TOOLS / "README.md").read_text(encoding="utf-8")
        data = guide.split("```csv\n")[1].split("```")[0]
        result = self.assess(data)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.count("unassisted full successes: 1"), 2)
        self.assertIn("regression: 1 yes, 1 no, 1 unknown", result.stdout)
        self.assertIn("assisted: 1 yes, 2 no, 0 unknown", result.stdout)
        self.assertIn("review_minutes: 16 recorded, 0 unknown", result.stdout)
        self.assertIn("review_minutes: 12 recorded, 1 unknown", result.stdout)
        self.assertIn("wins=1, losses=1, ties=0, incomplete=1", result.stdout)

    def test_constraints_and_missing_time(self):
        result = self.assess(
            HEADER + BASELINE +
            "two,candidate,yes,no,no,no,3\n"
            "one,candidate,yes,no,yes,no,?\n"
            "two,baseline,yes,no,yes,no,2\n"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("constraints_met: 1 yes, 1 no, 0 unknown", result.stdout)
        self.assertIn("wins=0, losses=1, ties=1, incomplete=0", result.stdout)

    def test_rejects_invalid_trials_before_printing(self):
        for data, reason in [
            ("ticket,arm\n", "expected header"),
            (HEADER, "no tickets"),
            (HEADER + BASELINE, "missing candidate"),
            (HEADER + BASELINE * 2, "duplicate baseline"),
            (HEADER + "one,candidate,yes,no,yes,no\n", "expected 7 columns"),
            (HEADER + "one,other,yes,no,yes,no,2\n", "invalid ticket or arm"),
            (HEADER + "one,candidate,yes,,yes,no,2\n", "for regression"),
            (HEADER + "one,candidate,yes,no,yes,no,-2\n", "whole review_minutes"),
        ]:
            with self.subTest(reason=reason):
                result = self.assess(data)
                self.assertEqual(result.returncode, 2)
                self.assertIn(reason, result.stderr)
                self.assertEqual(result.stdout, "")
