import hashlib
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from itertools import combinations_with_replacement
from pathlib import Path
from unittest.mock import patch

from experiments.stage4a_synthetic import write_windows
from nir_devprofiles.__main__ import main
from nir_devprofiles.github_api import query_bounds, utc_instant
from nir_devprofiles.volume import account_measures, fit_volume_cutoff, volume_report


def account(author, commits, days=1, merges=0):
    return {"repo_id": 17, "author_id": author, "observed_commit_count": commits,
            "observed_active_days": days, "observed_merge_commit_count": merges}


def manifest(rows, start, end):
    received = sum(row["observed_commit_count"] for row in rows)
    return {
        "schema_version": 2, "coverage": "complete", "repo_id": 17,
        "query": {"sha": "a" * 40, "per_page": 100, **query_bounds(utc_instant(start), utc_instant(end))},
        "start_utc": start, "end_utc": end, "data_kind": "synthetic",
        "pages_fetched": received // 100 + 1, "page_limit": 10,
        "received": received, "counts": {"retained": received},
    }


def inputs(first, second):
    mid = "2000-01-08T00:00:00Z"
    return (first, manifest(first, "2000-01-01T00:00:00Z", mid),
            second, manifest(second, mid, "2000-01-15T00:00:00Z"))


class VolumeTests(unittest.TestCase):
    def test_cutoff_matches_exhaustive_search_on_small_distributions(self):
        for size in range(1, 8):
            for counts in combinations_with_replacement(range(1, 6), size):
                candidates = set(counts) - {max(counts)}
                scores = [(abs(sum(c <= t for c in counts) - sum(c > t for c in counts)), t)
                          for t in candidates]
                expected = min(scores)[1] if scores else None
                self.assertEqual(fit_volume_cutoff([{"C": c} for c in counts]), expected, counts)

    def test_account_table_and_report_are_invariant_to_row_order(self):
        first = [account(3, 5, 2, 1), account(1, 1), account(2, 4, 3)]
        second = [account(1, 2), account(4, 9, 3)]
        rows = account_measures(first, 17, 10)
        self.assertEqual([row["author_id"] for row in rows], [1, 2, 3])
        self.assertEqual(rows[-1], {"repo_id": 17, "author_id": 3, "C": 5, "D": 2, "C/D": 2.5, "M": 1})
        self.assertEqual(rows, account_measures(first[::-1], 17, 10))
        self.assertEqual(volume_report(*inputs(first, second)),
                         volume_report(*inputs(first[::-1], second[::-1])))

    def test_reject_contradictory_complete_manifests(self):
        first, m1, second, m2 = inputs([account(1, 2)], [])
        for changes in ({"pages_fetched": 2}, {"page_limit": 0}, {"received": 1},
                        {"counts": {"retained": 2, "duplicate": False}},
                        {"error": "failed"}, {"query": {**m1["query"], "per_page": 2}}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                volume_report(first, {**m1, **changes}, second, m2)

    def test_cutoff_uses_distinct_counts_and_lower_tie_break(self):
        for counts, expected in (([8, 4, 1], 1), ([1, 1, 5, 5, 9, 9], 1),
                                 ([1, 1, 3, 7, 7, 10], 3), ([7] * 20 + [9, 10], 7)):
            with self.subTest(expected=expected, counts=counts):
                self.assertEqual(fit_volume_cutoff([{"C": c} for c in counts]), expected)

    def test_frozen_fit_includes_nonreturners_and_ignores_w2_distribution(self):
        first = [account(i, i) for i in range(1, 6)]
        second = [account(4, 20), account(5, 40), account(6, 2), account(7, 30)]
        report = volume_report(*inputs(first, second))
        # Refitting on W2 would choose 20. Fitting on only returning W1 rows would choose 4.
        self.assertEqual(report["w1_cutoff"], 2)
        self.assertEqual(report["w1"]["at_cutoff"], 1)
        self.assertEqual(report["w2"]["at_cutoff"], 1)
        self.assertEqual(report["w1"]["one_commit"], 1)
        self.assertEqual(report["w2"]["repeat_commits"], 4)
        self.assertEqual(report["coverage"], {"returning": 2, "w1_only": 3, "w2_only": 2,
                                              "returning_fraction_w1": 0.4, "returning_fraction_w2": 0.5})
        self.assertEqual(report["w2"]["groups"]["at_or_below"]["accounts"], 1)
        self.assertEqual(report["w2"]["groups"]["above"]["accounts"], 3)
        changed = [account(8, 80)]
        other = volume_report(*inputs(first[::-1], changed))
        self.assertEqual(other["w1"], report["w1"])
        self.assertEqual(other["w1_cutoff"], report["w1_cutoff"])
        self.assertEqual(other["coverage"]["returning"], 0)
        self.assertIsNone(other["w2"]["groups"]["at_or_below"]["medians"]["C"])

    def test_heavy_ties_stay_in_one_group(self):
        first = [account(i, 1) for i in range(1, 21)] + [account(21, 9)]
        report = volume_report(*inputs(first, [account(20, 1)]))
        self.assertEqual(report["w1_cutoff"], 1)
        self.assertEqual(report["w1"]["at_cutoff"], 20)
        self.assertEqual(report["w1"]["groups"]["at_or_below"]["accounts"], 20)
        self.assertEqual(report["w1"]["groups"]["above"]["accounts"], 1)

    def test_uniform_or_empty_w1_keeps_descriptions_and_has_no_cutoff(self):
        for first in ([], [account(1, 3), account(2, 3)]):
            second = [account(1, 1), account(3, 4)]
            report = volume_report(*inputs(first, second))
            self.assertEqual(report["comparator_status"], "unavailable")
            self.assertIsNone(report["w1_cutoff"])
            self.assertIsNone(report["w2"]["groups"])
            self.assertIsNone(report["w1"]["at_cutoff"])
            self.assertEqual(report["w2"]["one_commit"], 1)
            self.assertEqual(report["w2"]["medians"]["C"], 2.5)

    def test_empty_w2_keeps_w1_fit_and_marks_medians_missing(self):
        report = volume_report(*inputs([account(1, 1), account(2, 2)], []))
        self.assertEqual(report["w1_cutoff"], 1)
        self.assertEqual(report["w2"]["accounts"], 0)
        self.assertEqual(report["w2"]["at_cutoff"], 0)
        self.assertIsNone(report["w2"]["groups"]["above"]["medians"]["C/D"])
        self.assertIsNone(report["coverage"]["returning_fraction_w2"])

    def test_rename_and_reused_login_do_not_change_matching(self):
        first = [dict(account(1, 2), author_login="old"), account(2, 4)]
        second = [dict(account(1, 2), author_login="new"), dict(account(9, 1), author_login="old")]
        report = volume_report(*inputs(first, second))
        self.assertEqual(report["coverage"]["returning"], 1)
        self.assertEqual(report["coverage"]["w2_only"], 1)
        self.assertNotIn("author_", json.dumps(report))

    def test_validate_ids_counts_ratios_and_uniqueness(self):
        for field, values in {"repo_id": (18, True, "17"), "author_id": (0, False, -2, "3"),
                              "observed_commit_count": (True, 0, 1, 2.5),
                              "observed_active_days": (0, 4, True),
                              "observed_merge_commit_count": (-1, 4, False),
                              "commits_per_observed_date": (1, float("nan"))}.items():
            for value in values:
                with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                    account_measures([{**account(1, 3, 2), field: value}], 17, 3)
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            account_measures([account(1, 1), account(1, 2)], 17, 3)
        with self.assertRaisesRegex(ValueError, "retained"):
            account_measures([account(1, 1)], 17, 4)

    def test_reject_inconsistent_repo_pin_kind_and_window_order(self):
        first, m1, second, m2 = inputs([], [])
        for override in ({"repo_id": 1}, {"query": {**m2["query"], "sha": "b" * 40}},
                         {"query": {**m2["query"], "sha": "main"}},
                         {"query": {**m2["query"], "since": m2["end_utc"]}},
                         {"start_utc": "2000-01-07T00:00:00Z"}, {"start_utc": "2000-01-09T00:00:00Z"},
                         {"end_utc": "2000-01-16T00:00:00Z"}, {"coverage": "failed"},
                         {"data_kind": "collected"}):
            wrong = {**m2, **override}
            if "start_utc" in override or "end_utc" in override:
                wrong["query"] = {**m2["query"], **query_bounds(utc_instant(wrong["start_utc"]),
                                                               utc_instant(wrong["end_utc"]))}
            with self.subTest(override=override), self.assertRaises(ValueError):
                volume_report(first, m1, second, wrong)


class VolumeCliTests(unittest.TestCase):
    def setUp(self):
        self.directory = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(patch("nir_devprofiles.__main__.DATA_DIR", self.directory))
        self.enterContext(redirect_stdout(io.StringIO()))
        self.enterContext(redirect_stderr(io.StringIO()))
        write_windows(self.directory)
        self.output = self.directory / "report.json"
        self.args = ["volume-baseline", "--w1", str(self.directory / "w1.jsonl"),
                     "--w2", str(self.directory / "w2.jsonl"), "--out"]

    def test_non_ascii_path_with_restricted_console_encoding(self):
        destination = self.directory / "НИР" / "report.json"
        with io.TextIOWrapper(io.BytesIO(), encoding="ascii") as console:
            with redirect_stdout(console):
                self.assertEqual(main([*self.args, str(destination)]), 0)
        self.assertEqual(json.loads(destination.read_bytes())["data_kind"], "synthetic")

    def test_synthetic_replay_has_expected_medians_and_identical_bytes(self):
        self.assertEqual(main([*self.args, str(self.output)]), 0)
        content = self.output.read_bytes()
        report = json.loads(content)
        example = Path(__file__).resolve().parents[1] / "experiments" / "stage4a_synthetic_report.json"
        self.assertEqual(content.decode(), example.read_text(encoding="utf-8"))
        self.assertEqual(report["data_kind"], "synthetic")
        self.assertEqual(report["w1_cutoff"], 2)
        self.assertEqual(report["w1"]["medians"], {"C": 3, "D": 2, "C/D": 5/3, "M": 1})
        self.assertEqual(report["w2"]["groups"]["above"]["medians"], {"C": 11, "D": 5, "C/D": 2, "M": 1.5})
        self.assertEqual(report["coverage"]["returning"], 2)
        for field in (b"author_id", b"fixture-", b"author_login"):
            self.assertNotIn(field, content)
        replay = self.directory / "replay.json"
        self.assertEqual(main([*self.args, str(replay)]), 0)
        self.assertEqual(content, replay.read_bytes())

    def test_incomplete_or_corrupt_snapshot_fails_before_report(self):
        path = self.directory / "w2.manifest.json"
        manifest = json.loads(path.read_bytes())
        for change in ({"coverage": "possibly_truncated"}, {"snapshot_sha256": "0" * 64}):
            path.write_text(json.dumps({**manifest, **change}))
            with self.subTest(change=change), self.assertRaises(SystemExit):
                main([*self.args, str(self.output)])
            self.assertFalse(self.output.exists())

    def test_retained_records_must_match_manifest_even_with_valid_checksum(self):
        path = self.directory / "w2.jsonl"
        meta = path.with_suffix(".manifest.json")
        manifest = json.loads(meta.read_bytes())
        original = [json.loads(line) for line in path.read_bytes().splitlines()]
        w1_sha = json.loads((self.directory / "w1.jsonl").read_bytes().splitlines()[0])["sha"]
        for update in ({"repo_id": 5}, {"repo_id": True}, {"committed_at": manifest["end_utc"]},
                       {"author_type": "Bot"}, {"author_id": None},
                       {"parent_count": -1}, {"sha": original[1]["sha"]}, {"sha": w1_sha}):
            records = deepcopy(original)
            records[0].update(update)
            content = "".join(json.dumps(row) + "\n" for row in records).encode()
            path.write_bytes(content)
            meta.write_text(json.dumps({**manifest, "snapshot_sha256": hashlib.sha256(content).hexdigest()}))
            with self.subTest(update=update), self.assertRaises(SystemExit):
                main([*self.args, str(self.output)])
            self.assertFalse(self.output.exists())
