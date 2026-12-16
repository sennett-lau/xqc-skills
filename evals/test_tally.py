"""Check the Zerg CLI with synthetic worker records, without launching agents."""

import subprocess
import sys
import unittest
from pathlib import Path

CLI = Path(__file__).resolve().parents[1] / "skills/zerg/scripts/tally.py"


def run_tally(size, *args):
    return subprocess.run([sys.executable, str(CLI), str(size), *args],
                          capture_output=True, text=True, check=False)


class SwarmCounts(unittest.TestCase):
    def test_ten_solo_reports_are_zero_swarms(self):
        args = [item for i in range(10) for item in ("--checked", str(i))]
        self.assertEqual(run_tally(2, *args).stdout.strip(),
                         "0/10 groups · 10/20 workers delivered · 10× swarm incomplete")

    def test_unused_budget_does_not_count(self):
        self.assertEqual(run_tally(3, "--checked", "a", "b", "c").stdout.strip(),
                         "1/10 groups · 3/30 workers delivered · 10× swarm incomplete")
        self.assertIn("0/10 groups · 0/30", run_tally(3).stdout)

    def test_full_headcount_still_needs_reconciliation(self):
        args = [item for i in range(10) for item in ("--checked", f"a{i}", f"b{i}")]
        self.assertEqual(run_tally(2, *args).stdout.strip(),
                         "10/10 groups · 20/20 workers delivered · 10× swarm complete")
        args[0] = "--pending"
        self.assertEqual(run_tally(2, *args).stdout.strip(),
                         "9/10 groups · 20/20 workers delivered · 10× swarm incomplete")

    def test_invalid_plans(self):
        for args in [(1,), (2, "--checked", "a", "b", "c"),
                     (2, "--checked", "a", "--pending", "a"),
                     (2, *[item for i in range(11) for item in ("--pending", str(i))])]:
            with self.subTest(args=args):
                self.assertEqual(run_tally(*args).returncode, 2)


if __name__ == "__main__":
    unittest.main()
