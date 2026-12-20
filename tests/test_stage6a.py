"""Synthetic Stage 6A fixtures. Never read a private snapshot in the test suite."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from sklearn.cluster import KMeans

from experiments.stage6a.__main__ import main, verify_inventory
from experiments.stage6a.sensitivity import (
    analyze, checked_agreement, common_returners, fit_run, initialization,
)


def commits(counts, month):
    rows = []
    for account, count in enumerate(counts, 1):
        for day in range(1, count + 1):
            rows.append(dict(repo_id=9, author_id=account,
                             sha=f"{month * 10000 + account * 100 + day:040x}",
                             committed_at=f"2026-{month:02}-{day:02}T00:00:00Z",
                             parent_count=1))
    return rows


def windows(n=10):
    counts = [1] * (n // 2) + [3] * (n - n // 2)
    return {"w1": commits(counts, 6), "w2": commits(counts, 8)}


class SensitivityTests(unittest.TestCase):
    def test_seed_options_and_full_w1_including_departures(self):
        data = windows(12)
        data["w2"] = []
        run = fit_run(9, data, exclude_merges=False)
        with patch("experiments.stage6a.sensitivity.KMeans", wraps=KMeans) as constructor:
            result = initialization(run)
        self.assertEqual([call.kwargs for call in constructor.call_args_list], [
            dict(n_clusters=2, init="k-means++", n_init=20, random_state=i, algorithm="lloyd")
            for i in range(10)])
        self.assertEqual(result["valid"], 10)
        self.assertEqual(result["ari"], dict(min=1, max=1, mean=1, population_sd=0))
        for i, entry in enumerate(result["runs"]):
            self.assertEqual(entry["seed"], i)
            self.assertEqual(entry["primary_by_seed"], [[6, 0], [0, 6]])
        self.assertEqual(run.report["kmeans"]["random_state"], 42)
        self.assertNotIn("ari", run.report["temporal"]["kmeans"])

    def test_seed_gates_on_account_and_both_group_sizes(self):
        for counts in ([1] * 4 + [3] * 5, [1] + [3] * 9):
            run = fit_run(9, {"w1": commits(counts, 6), "w2": []}, exclude_merges=False)
            with self.subTest(counts=counts), patch("nir_devprofiles.stability.adjusted_rand_score") as ari:
                report = initialization(run)
                ari.assert_not_called()
                self.assertEqual(report["valid"], 0)
                self.assertNotIn("ari", report)
                self.assertEqual(len(report["runs"]), 10)
                for entry in report["runs"]:
                    self.assertIn("W1 accounts", " ".join(entry["reasons"]))
                    self.assertNotIn("ari", entry)

    def test_degenerate_seed_excluded_from_statistics(self):
        run = fit_run(9, windows(), exclude_merges=False)
        original = KMeans.fit

        def sometimes_degenerate(estimator, x):
            original(estimator, x)
            if estimator.random_state == 4:
                estimator.cluster_centers_[0] = estimator.cluster_centers_[1]
            return estimator

        with patch.object(KMeans, "fit", sometimes_degenerate):
            result = initialization(run)
        self.assertEqual(result["valid"], 9)
        self.assertEqual(result["runs"][4]["status"], "inconclusive")
        self.assertNotIn("ari", result["runs"][4])
        self.assertEqual(result["ari"]["mean"], 1)

    def test_remove_all_merges_rebuild_dates_and_retain_root_commits(self):
        data = windows()
        for rows in data.values():
            rows[0]["parent_count"] = 0
            for row in rows:
                if row["author_id"] > 5 and "03T" in row["committed_at"]:
                    row["parent_count"] = 3
        before = deepcopy(data)
        result = analyze(9, data)
        self.assertEqual(data, before)
        excluded = result["merge_excluded"]
        self.assertEqual(excluded["retained"], {"w1": 15, "w2": 15})
        for w in ("w1", "w2"):
            self.assertEqual(excluded[w]["groups"]["above"]["medians"],
                             {"C": 2, "D": 2, "C/D": 1, "M": 0})
            self.assertEqual(excluded[w]["accounts"], 10)
        self.assertEqual(excluded["temporal"]["kmeans_minus_volume"], 0)
        self.assertNotEqual(result["primary"]["kmeans"]["w1_fit"], excluded["kmeans"]["w1_fit"])
        self.assertNotIn("author_id", json.dumps(result))
        self.assertNotIn("committed_at", json.dumps(result))
        self.assertNotIn(data["w1"][0]["sha"], json.dumps(result))

    def test_only_merge_account_vanishes_and_common_gate_is_rechecked_without_fit(self):
        data = windows()
        data["w2"][0]["parent_count"] = 2
        primary = fit_run(9, data, exclude_merges=False)
        excluded = fit_run(9, data, exclude_merges=True)
        self.assertEqual(excluded.report["coverage"]["w1_only"], 1)
        self.assertEqual(primary.report["temporal"]["volume"]["ari"], 1)
        with patch.object(KMeans, "fit", side_effect=AssertionError), \
                patch("experiments.stage6a.sensitivity.fit_volume_cutoff", side_effect=AssertionError):
            result = common_returners(primary, excluded)
        self.assertEqual((result["accounts"], result["lost_from_primary"]), (9, 1))
        self.assertEqual(result["lost_from_excluded"], 0)
        for name in ("primary", "merge_excluded"):
            self.assertNotIn("kmeans_minus_volume", result[name])
            for method in ("volume", "kmeans"):
                self.assertEqual(result[name][method]["transitions"], [[4, 0], [0, 5]])
                self.assertNotIn("ari", result[name][method])

    def test_common_keys_separate_attrition_from_reassignment(self):
        data = windows(12)
        data["w1"][0]["parent_count"] = 2
        for row in data["w2"]:
            if row["author_id"] == 12 and "01T" not in row["committed_at"]:
                row["parent_count"] = 2
        result = analyze(9, data)["common_returners"]
        self.assertEqual(result["accounts"], 11)
        self.assertEqual(result["primary"]["volume"]["ari"], 1)
        self.assertLess(result["merge_excluded"]["volume"]["ari"], 1)
        self.assertEqual(result["primary_by_merge_excluded"]["volume"],
                         {"w1": [[5, 0], [0, 6]], "w2": [[5, 0], [1, 5]]})

    def test_eligible_volume_does_not_override_sparse_kmeans(self):
        rows = [1] * 5 + [2] * 4 + [30]
        data = {"w1": commits(rows, 6), "w2": commits(rows, 8)}
        temporal = fit_run(9, data, exclude_merges=True).report["temporal"]
        self.assertEqual(temporal["volume"]["ari"], 1)
        self.assertEqual(temporal["kmeans"]["paired_totals"]["w1"], [9, 1])
        self.assertNotIn("ari", temporal["kmeans"])
        self.assertNotIn("kmeans_minus_volume", temporal)

    def test_refit_cutoff_and_freeze_it_for_w2(self):
        data = {"w1": commits([2] * 5 + [4] * 5, 6), "w2": commits([2] * 5 + [4] * 5, 8)}
        for row in data["w1"]:
            if "02T" in row["committed_at"]:
                row["parent_count"] = 2
        result = analyze(9, data)
        self.assertEqual(result["primary"]["w1_cutoff"], 2)
        excluded = result["merge_excluded"]
        self.assertEqual(excluded["w1_cutoff"], 1)
        self.assertEqual(excluded["w2"]["at_cutoff"], 0)
        self.assertEqual(excluded["temporal"]["volume"]["transitions"], [[0, 5], [0, 5]])
        self.assertNotIn("ari", excluded["temporal"]["volume"])

    def test_unavailable_reference_and_empty_filtered_windows(self):
        data = windows(1)
        for window in data.values():
            for row in window:
                row["parent_count"] = 2
        report = analyze(9, data)
        self.assertEqual(report["initialization"]["runs"], [])
        self.assertEqual(report["initialization"]["valid"], 0)
        self.assertEqual(report["common_returners"]["accounts"], 0)
        excluded = report["merge_excluded"]
        self.assertIsNone(excluded["coverage"]["returning_fraction_w1"])
        self.assertIsNone(excluded["temporal"]["kmeans"]["transitions"])
        self.assertNotIn("kmeans_minus_volume", excluded["temporal"])

    def test_determinism_and_primary_guard(self):
        data = windows()
        expected = analyze(9, data)
        reversed_data = {w: rows[::-1] for w, rows in data.items()}
        self.assertEqual(expected, analyze(9, reversed_data))
        with self.assertRaisesRegex(ValueError, "Stage 5C"):
            analyze(9, data, expected={})

    def test_independent_ari_guard(self):
        with patch("nir_devprofiles.stability.adjusted_rand_score", return_value=0):
            with self.assertRaisesRegex(ValueError, "ARI mismatch"):
                checked_agreement([0, 1] * 5, [0, 1] * 5)

    def test_driver_refuses_overwrites_and_other_output_directories(self):
        with patch("experiments.stage6a.__main__.replay") as replay:
            with patch("sys.argv", ["stage6a", "--out", "data/stage5b-v1/example.json"]):
                with self.assertRaisesRegex(ValueError, "stage6a"):
                    main()
            with patch("sys.argv", ["stage6a", "--out", "data/stage6a/example.json"]), \
                    patch.object(Path, "exists", return_value=True):
                with self.assertRaises(FileExistsError):
                    main()
            replay.assert_not_called()

    def test_inventory_rejects_tampering_missing_entries_and_duplicates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            index = root / "SHA256SUMS"
            for number in range(31):
                (root / str(number)).write_bytes(b"fixture")
            lines = [f"{sha256(b'fixture').hexdigest()}  {i}\n" for i in range(31)]
            index.write_text("".join(lines))
            verify_inventory(root)
            for changes in (lines[1:], lines + lines[:1], ["0  ../other\n"] + lines[1:]):
                index.write_text("".join(changes))
                with self.assertRaises(ValueError):
                    verify_inventory(root)
            index.write_text("".join(lines))
            (root / "2").write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "checksum"):
                verify_inventory(root)
