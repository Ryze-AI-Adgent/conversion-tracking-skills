"""Exercise the release gate CLI with complete and incomplete candidate evidence."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "skills/conversion-release-gate/scripts/release_gate.py"
HEADER = "candidate,case,observed_events,evidence_ref\n"


class ReleaseGateTest(unittest.TestCase):
    def run_gate(self, observations):
        with tempfile.TemporaryDirectory() as workdir:
            runs = Path(workdir) / "runs.csv"
            runs.write_text(observations, encoding="utf-8")
            return subprocess.run(
                [sys.executable, "-B", str(SCRIPT),
                 "examples/data/release-gate/required-cases.csv", str(runs),
                 "--candidate", "checkout-v2"],
                cwd=REPO, capture_output=True, text=True,
            )

    def test_header_only_reports_every_case_missing(self):
        result = self.run_gate(HEADER)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), {
            "candidate": "checkout-v2",
            "decision": "hold",
            "passed": [],
            "failed": [],
            "missing": ["desktop-granted", "mobile-granted", "mobile-denied"],
        })

    def test_missing_header_and_malformed_row_still_fail(self):
        for observations, message in (
            ("candidate,case,observed_events\n", "missing columns: evidence_ref"),
            (HEADER + "checkout-v2,desktop-granted,1\n", "row width differs from header"),
            (HEADER + "checkout-v2,desktop-granted,-1,capture\n", "non-negative integers"),
        ):
            with self.subTest(message=message):
                result = self.run_gate(observations)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn(message, result.stderr)
                self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
