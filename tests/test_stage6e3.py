"""Public consistency checks. Never invoke a worker or access an archive."""
import unittest

from experiments.replication.config import read
from scripts.verify_stage6e3 import REPORT, audit, audit_ledger


class RecoveryRecordTests(unittest.TestCase):
    def test_published_evidence(self):
        audit(read(REPORT))

    def test_cannot_reset_or_restart(self):
        for section, key, value in (("prior", "study_rest", 0), ("cumulative", "git_cases", 6),
                                    ("recovery", "retries", 1), ("additional_limits", "campaigns", 2)):
            with self.subTest(section=section, key=key), self.assertRaises(ValueError):
                record = read(REPORT)
                record["ledger"][section][key] = value
                audit_ledger(record)

    def test_replay_does_not_consume_requests(self):
        record = read(REPORT)
        record["offline"]["new_requests"] = 48
        with self.assertRaisesRegex(ValueError, "charges"):
            audit_ledger(record)

    def test_missing_window_rejected(self):
        record = read(REPORT)
        del record["campaign"]["matched_reference"]["pallets/flask"]["windows"]["w2"]
        with self.assertRaisesRegex(ValueError, "reference"):
            audit_ledger(record)

    def test_omissions_are_part_of_the_result(self):
        record = read(REPORT)
        record["checks"]["omitted"]["temporal"] -= 1
        with self.assertRaisesRegex(ValueError, "comparisons"):
            audit(record)

    def test_numerical_match_cannot_erase_byte_failure(self):
        record = read(REPORT)
        record["offline"]["extra_public_byte_check"]["stage6b4/results.json"] = "match"
        with self.assertRaisesRegex(ValueError, "boundary"):
            audit(record)
