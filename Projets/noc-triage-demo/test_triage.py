import tempfile
import unittest
from pathlib import Path

from triage import load_alarms, summarize


class TriageTests(unittest.TestCase):
    def test_latest_state_clears_an_alarm_and_priority_sorts_groups(self):
        source = Path(__file__).with_name("sample_alarms.csv")
        groups = summarize(load_alarms(source))
        self.assertEqual([x["service"] for x in groups],
                         ["SERVICE-ALPHA", "SERVICE-GAMMA", "SERVICE-BETA"])
        self.assertEqual(groups[0]["alarm_ids"], ["A-002"])
        self.assertEqual(groups[0]["severity"], "CRITICAL")

    def test_invalid_input_reports_line(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.csv"
            path.write_text("timestamp,alarm_id,equipment,service,severity,state\n"
                            "2026-12-01T10:00:00,A-1,R1,S1,UNKNOWN,ACTIVE\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Ligne 2"):
                load_alarms(path)


if __name__ == "__main__":
    unittest.main()
