"""Synthetic checks of Stage 6B.3b reporting. No access to study archives."""
from pathlib import Path
import tempfile
import unittest

from experiments.replication.config import save
from scripts.verify_stage6b3b import check_receipts, describe


def rows(*accounts):
    return [{"author_id": account, "parent_count": 1} for account in accounts]


class CoverageReportTests(unittest.TestCase):
    def test_returners_use_both_denominators_and_preserve_singletons(self):
        windows = {"w1": rows(2, 1, 1, 3), "w2": rows(3, 4, 3, 4, 2, 5)}
        windows["w1"][0]["parent_count"] = 3
        summaries, paired = describe(windows)
        self.assertEqual(summaries["w1"], {"accounts": 3, "single": 2, "repeat": 1, "multi_parent": 1})
        self.assertEqual(summaries["w2"], {"accounts": 4, "single": 2, "repeat": 2, "multi_parent": 0})
        self.assertEqual(paired, {"returning": 2, "w1_only": 1, "w2_only": 2,
                                  "returning_percent_w1": 66.67, "returning_percent_w2": 50.0,
                                  "minimum_ten_met": False})

    def test_empty_denominator_and_feasibility_boundary(self):
        _, paired = describe({"w1": [], "w2": rows(1)})
        self.assertIsNone(paired["returning_percent_w1"])
        self.assertEqual(paired["returning_percent_w2"], 0)
        for size in (9, 10):
            _, paired = describe({"w1": rows(*range(1, 11)), "w2": rows(*range(1, size + 1))})
            self.assertEqual(paired["minimum_ten_met"], size == 10)

    def test_receipt_rejects_misdated_or_omitted_traffic(self):
        start, end = "2026-01-01T00:00:00Z", "2026-01-01T00:00:01Z"
        status = {"start": start, "end": end, "exit_code": 0, "requests": 1,
                  "attempts": {"eligibility": 1}}
        with tempfile.TemporaryDirectory() as tmp:
            for stamp in (1767225600, 1767225602):
                folder = Path(tmp) / str(stamp)
                event = {"time": stamp, "status": 200, "retryable": False}
                save(folder / "eligibility-1/attempt.json", {"start": start, "end": end, "events": [event]})
                if stamp == 1767225600:
                    check_receipts(folder, status, {"eligibility": 1})
                else:
                    with self.assertRaises(ValueError):
                        check_receipts(folder, status, {"eligibility": 1})
                with self.assertRaises(ValueError):
                    check_receipts(folder, status, {"eligibility": 2})
