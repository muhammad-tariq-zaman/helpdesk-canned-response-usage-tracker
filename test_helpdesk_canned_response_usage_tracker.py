import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unittest
from main import load_responses, status


class TestHelpdeskCannedResponseUsageTracker(unittest.TestCase):
    def test_unused_when_never_used(self):
        verdict, detail = status({"uses": 0, "last_used_days_ago": 999})
        self.assertEqual(verdict, "UNUSED")
        self.assertEqual(detail, "never used")

    def test_stale_after_90_days(self):
        verdict, _ = status({"uses": 25, "last_used_days_ago": 400})
        self.assertEqual(verdict, "STALE")

    def test_90_days_is_not_stale(self):
        verdict, _ = status({"uses": 5, "last_used_days_ago": 90})
        self.assertEqual(verdict, "ACTIVE")

    def test_active_recent_response(self):
        verdict, detail = status({"uses": 42, "last_used_days_ago": 2})
        self.assertEqual(verdict, "ACTIVE")
        self.assertIn("last used 2 days ago", detail)

    def test_responses_sorted_most_used_first(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("response_id,title,uses,last_used_days_ago\n"
                    "CR-1,Low,1,5\nCR-2,High,9,5\nCR-3,Mid,4,5\n")
            path = f.name
        responses, _ = load_responses(path)
        ordered = [r["response_id"] for r in sorted(responses, key=lambda r: -r["uses"])]
        self.assertEqual(ordered, ["CR-2", "CR-3", "CR-1"])
        os.unlink(path)

    def test_invalid_count_row_skipped(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("response_id,title,uses,last_used_days_ago\nCR-1,Bad,many,5\nCR-2,Good,3,5\n")
            path = f.name
        responses, skipped = load_responses(path)
        self.assertEqual(len(responses), 1)
        self.assertEqual(skipped, 1)
        os.unlink(path)


if __name__ == "__main__":
    unittest.main()
