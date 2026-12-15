import io
import json
import math
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score

from experiments.stage4b_synthetic import write_windows
from nir_devprofiles.__main__ import main
from nir_devprofiles.stability import FrozenKMeans, fit_kmeans, stability_report, temporal_agreement
from nir_devprofiles.volume import account_measures, volume_report
from tests.test_volume import account, inputs


def measures(rows):
    return account_measures(rows, 17, sum(r["observed_commit_count"] for r in rows))


def split(n=10):
    return [account(i, 2, 1) if i <= n // 2 else account(i, 4, 4) for i in range(1, n + 1)]


class FrozenFitTests(unittest.TestCase):
    def test_log_population_scaling_and_canonical_centers(self):
        rows = [account(1, 1)] + [account(i, 4, 2) for i in (2, 3, 4)]
        with patch("nir_devprofiles.stability.KMeans", wraps=KMeans) as constructor:
            model, reason = fit_kmeans(measures(rows))
        constructor.assert_called_once_with(n_clusters=2, init="k-means++", n_init=20,
                                            random_state=42, algorithm="lloyd")
        self.assertIsNone(reason)
        self.assertEqual(model.columns, ("D", "C/D"))
        np.testing.assert_allclose(model.means, [0.75 * math.log(2)] * 2)
        np.testing.assert_allclose(model.scales, [math.sqrt(3) / 4 * math.log(2)] * 2)
        np.testing.assert_allclose(model.centroids, [[-math.sqrt(3)] * 2, [1 / math.sqrt(3)] * 2])
        self.assertEqual(model.predict(measures(rows)), [0, 1, 1, 1])

    def test_fit_once_on_every_w1_row_before_pairing(self):
        first = [account(i, i) for i in range(1, 6)]
        second = [account(4, 9), account(5, 40), account(6, 40)]
        with patch.object(KMeans, "fit", autospec=True, side_effect=KMeans.fit) as fit:
            report = stability_report(*inputs(first, second))
        fit.assert_called_once()
        logs = np.log(np.arange(1, 6))
        np.testing.assert_allclose(fit.call_args.args[1], ((logs - logs.mean()) / logs.std())[:, None])
        self.assertEqual(report["w1_cutoff"], 2)
        self.assertEqual(report["coverage"]["returning"], 2)
        self.assertEqual(report["w2"]["kmeans_groups"][1]["accounts"], 3)
        returning_fit, _ = fit_kmeans(measures(first[-2:]))
        self.assertNotEqual(returning_fit.summary(), report["kmeans"]["w1_fit"])
        for changed in ([], [account(1, 50, 5)], first, [account(4, 1), account(5, 2)]):
            other = stability_report(*inputs(first[::-1], changed))
            for key in ("w1", "w1_cutoff", "kmeans"):
                self.assertEqual(other[key], report[key])

    def test_drop_each_constant_even_when_it_varies_in_w2(self):
        # Repeated nonzero logs can have a tiny floating point SD.
        for rows, column, w2 in (
            ([account(i, 3 if i < 10 else 9, 3) for i in range(1, 20)], "C/D",
             [account(1, 1), account(2, 6, 6), account(3, 9, 3)]),
            ([account(i, 3 if i < 10 else 9, 1 if i < 10 else 3) for i in range(1, 20)], "D",
             [account(1, 1), account(2, 40), account(3, 3, 3)]),
        ):
            with self.subTest(column=column):
                model, _ = fit_kmeans(measures(rows))
                self.assertEqual(model.columns, (column,))
                self.assertEqual(model.predict(measures(w2)), [0, 0, 1])

    def test_predict_exact_tie_and_empty_window(self):
        model = FrozenKMeans(("D",), (0.0,), (1.0,), ((-1.0,), (1.0,)))
        self.assertEqual(model.predict(measures([account(1, 4, 1), account(2, 4, 4)])), [0, 1])
        self.assertEqual(model.predict([]), [])

    def test_reversed_estimator_labels_do_not_reverse_tables(self):
        first = split()
        reference = stability_report(*inputs(first, first))
        original = KMeans.fit

        def reverse(estimator, x):
            original(estimator, x)
            estimator.cluster_centers_ = estimator.cluster_centers_[::-1]
            estimator.labels_ = 1 - estimator.labels_
            return estimator

        with patch.object(KMeans, "fit", reverse):
            self.assertEqual(stability_report(*inputs(first, first)), reference)

    def test_degenerate_estimator_does_not_force_labels_or_block_volume(self):
        for centers, labels in (([[0, 0], [0, 0]], [0, 1] * 5),
                                ([[0, 0], [1, 1]], [0] * 10),
                                ([[0, 0], [99, 99]], [0, 1] * 5)):
            with self.subTest(centers=centers), patch("nir_devprofiles.stability.KMeans") as estimator:
                fit = estimator.return_value.fit.return_value
                fit.cluster_centers_ = np.array(centers)
                fit.labels_ = np.array(labels)
                report = stability_report(*inputs(split(), split()))
                self.assertIsNone(report["kmeans"]["w1_fit"])
                self.assertIsNone(report["w2"]["kmeans_groups"])
                self.assertEqual(report["temporal"]["volume"]["ari"], 1)
                self.assertNotIn("ari", report["temporal"]["kmeans"])
                self.assertNotIn("kmeans_minus_volume", report["temporal"])


class AgreementTests(unittest.TestCase):
    def test_ten_pairs_two_in_smaller_group_and_zero_cells_are_valid(self):
        first = [0] * 8 + [1] * 2
        swapped = [1 - x for x in first]
        result = temporal_agreement(first, swapped)
        self.assertEqual(result["ari"], 1.0)
        self.assertEqual(result["transitions"], [[0, 8], [2, 0]])
        self.assertEqual(result["paired_totals"], {"w1": [8, 2], "w2": [2, 8]})

    def test_negative_ari_preserved_and_invariant_to_label_swap(self):
        first = [0] * 6 + [1] * 6
        second = [0, 1] * 6
        expected = adjusted_rand_score(first, second)
        self.assertLess(expected, 0)
        self.assertAlmostEqual(expected, -0.1)
        for labels in (second, second[::-1]):
            self.assertEqual(temporal_agreement(first, labels)["ari"], expected)

    def test_gate_checks_each_paired_margin_before_invoking_metric(self):
        good = [0, 1] * 5
        with patch("nir_devprofiles.stability.adjusted_rand_score") as score:
            for left, right, reason in (
                (good[:9], good[:9], "9 returning accounts"),
                ([0] + [1] * 9, good, "w1 group 0 has 1"),
                ([0] * 10, good, "w1 group 1 has 0"),
                (good, [1] * 10, "w2 group 0 has 0"),
                (good, [1] + [0] * 9, "w2 group 1 has 1"),
            ):
                with self.subTest(reason=reason):
                    result = temporal_agreement(left, right)
                    self.assertEqual(result["status"], "inconclusive")
                    self.assertIn(reason, " ".join(result["reasons"]))
                    self.assertNotIn("ari", result)
            score.assert_not_called()
        with self.assertRaises(ValueError):
            temporal_agreement(good, good[:-1])

    def test_nonfinite_score_is_inconclusive(self):
        with patch("nir_devprofiles.stability.adjusted_rand_score", return_value=float("nan")):
            temporal = stability_report(*inputs(split(), split()))["temporal"]
        self.assertNotIn("kmeans_minus_volume", temporal)
        for result in temporal.values():
            self.assertNotIn("ari", result)
            self.assertIn("undefined", result["reasons"][0])
        json.dumps(temporal, allow_nan=False)

    def test_uniform_count_can_still_split_by_dates_and_swap_groups(self):
        first = [account(i, 4, 1 if i <= 5 else 4) for i in range(1, 11)]
        second = [account(i, 4, 4 if i <= 5 else 1) for i in range(1, 11)]
        report = stability_report(*inputs(first, second))
        self.assertIsNone(report["w1_cutoff"])
        self.assertIsNone(report["w2"]["volume_by_kmeans"])
        temporal = report["temporal"]
        self.assertEqual(temporal["volume"]["status"], "inconclusive")
        self.assertEqual(temporal["kmeans"]["ari"], 1)
        self.assertEqual(temporal["kmeans"]["transitions"], [[0, 5], [5, 0]])
        self.assertNotIn("kmeans_minus_volume", temporal)

    def test_empty_singleton_or_constant_w1_retains_descriptions(self):
        with patch("nir_devprofiles.stability.KMeans") as estimator:
            for rows in ([], [account(1, 1)], [account(i, 3) for i in range(1, 11)]):
                report = stability_report(*inputs(rows, split()))
                self.assertEqual(report["w1"]["accounts"], len(rows))
                self.assertEqual(report["w2"]["accounts"], 10)
                self.assertIsNone(report["kmeans"]["w1_fit"])
                for method in report["temporal"].values():
                    self.assertEqual(method["status"], "inconclusive")
                    self.assertTrue(method["reasons"])
                    self.assertIsNone(method["transitions"])
                    self.assertNotIn("ari", method)
            estimator.assert_not_called()

    def test_no_returners_or_collapsed_w2_preserves_available_tables(self):
        for rows in ([], [account(99, 1)], [account(i, 2) for i in range(1, 11)]):
            report = stability_report(*inputs(split(), rows))
            self.assertIsNone(report["w2"]["kmeans_groups"][1]["medians"]["D"])
            paired = 10 if len(rows) == 10 else 0
            self.assertEqual(report["coverage"]["returning"], paired)
            for result in report["temporal"].values():
                self.assertEqual(result["status"], "inconclusive")
                self.assertNotIn("ari", result)
                self.assertEqual(result["paired_totals"]["w2"], [paired, 0])

    def test_full_groups_cannot_rescue_singleton_among_returners(self):
        first = split(18)
        second = first[:10] + [account(19, 4, 4)]
        report = stability_report(*inputs(first, second))
        self.assertEqual(report["w2"]["kmeans_groups"][1]["accounts"], 2)
        for result in report["temporal"].values():
            self.assertEqual(result["paired_totals"]["w1"], [9, 1])
            self.assertEqual(result["paired_totals"]["w2"], [9, 1])
            self.assertNotIn("ari", result)

    def test_comparison_requires_both_methods_on_same_pairs(self):
        # W2 has two count groups but all accounts concentrate commits on one date.
        second = [account(i, 2 if i <= 5 else 4) for i in range(1, 11)]
        report = stability_report(*inputs(split(), second))
        temporal = report["temporal"]
        self.assertEqual(temporal["volume"]["ari"], 1)
        self.assertEqual(temporal["kmeans"]["paired_totals"]["w2"], [10, 0])
        self.assertNotIn("kmeans_minus_volume", temporal)

    def test_numeric_identity_order_and_volume_parity(self):
        first = [dict(row, author_login="old") for row in split()]
        second = [dict(row, author_login="renamed") for row in split()[1:]]
        second.append(dict(account(99, 2), author_login="old"))
        report = stability_report(*inputs(first, second))
        self.assertEqual(report, stability_report(*inputs(first[::-1], second[::-1])))
        self.assertEqual(report["coverage"]["returning"], 9)
        volume = volume_report(*inputs(first, second))
        self.assertEqual(report["coverage"], volume["coverage"])
        for window in ("w1", "w2"):
            self.assertEqual({key: report[window][key] for key in volume[window]}, volume[window])
        self.assertNotIn("renamed", json.dumps(report))


class StabilityCliTests(unittest.TestCase):
    def setUp(self):
        self.directory = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(patch("nir_devprofiles.__main__.DATA_DIR", self.directory))
        self.enterContext(redirect_stdout(io.StringIO()))
        self.enterContext(redirect_stderr(io.StringIO()))
        write_windows(self.directory)
        self.args = ["stability", "--w1", str(self.directory / "w1.jsonl"),
                     "--w2", str(self.directory / "w2.jsonl"), "--out"]
        self.output = self.directory / "report.json"

    def test_synthetic_replay_against_hand_counted_pairs_and_reference_scores(self):
        self.assertEqual(main([*self.args, str(self.output)]), 0)
        report = json.loads(self.output.read_bytes())
        self.assertEqual(report["coverage"], {"w1_only": 2, "w2_only": 1, "returning": 10,
                                              "returning_fraction_w1": 10/12, "returning_fraction_w2": 10/11})
        self.assertEqual(report["w1_cutoff"], 3)
        self.assertEqual(report["w1"]["volume_by_kmeans"], [[3, 3], [3, 3]])
        self.assertEqual(report["w2"]["volume_by_kmeans"], [[3, 1], [2, 5]])
        self.assertEqual(report["w1"]["kmeans_groups"][1],
                         {"accounts": 6, "medians": {"C": 3.5, "D": 3.5, "C/D": 1, "M": 0}})
        result = report["temporal"]
        self.assertEqual(result["volume"]["transitions"], [[3, 2], [0, 5]])
        self.assertEqual(result["kmeans"]["transitions"], [[4, 1], [0, 5]])
        volume = adjusted_rand_score([0, 0, 0, 1, 1, 0, 0, 1, 1, 1], [0, 1, 0, 1, 1, 0, 1, 1, 1, 1])
        candidate = adjusted_rand_score([0] * 5 + [1] * 5, [0] * 4 + [1] * 6)
        self.assertEqual(result["volume"]["ari"], volume)
        self.assertEqual(result["kmeans"]["ari"], candidate)
        self.assertEqual(result["kmeans_minus_volume"], candidate - volume)

    def test_repeated_output_matches_checked_in_aggregate_without_identifiers(self):
        replay = self.directory / "replay.json"
        for path in (self.output, replay):
            self.assertEqual(main([*self.args, str(path)]), 0)
        content = self.output.read_bytes()
        self.assertEqual(content, replay.read_bytes())
        example = Path(__file__).resolve().parents[1] / "experiments" / "stage4b_synthetic_report.json"
        self.assertEqual(content.decode(), example.read_text(encoding="utf-8"))
        self.assertEqual(json.loads(content)["data_kind"], "synthetic")
        for field in (b"author", b"repo_id", b"sha", b"fixture-", b"login", b"email"):
            self.assertNotIn(field, content)
        with self.assertRaises(SystemExit):
            main([*self.args, str(self.output)])
        self.assertEqual(self.output.read_bytes(), content)

    def test_invalid_snapshots_fail_before_fitting_or_writing(self):
        path = self.directory / "w2.manifest.json"
        original = json.loads(path.read_bytes())
        for change, message in (
            ({"coverage": "failed"}, "W2: Expected complete v2 coverage, got 'failed'"),
            ({"coverage": "possibly_truncated"}, "possibly_truncated"),
            ({"schema_version": 1}, "v2 window"),
            ({"pages_fetched": 2}, "Coverage evidence"),
            ({"snapshot_sha256": "0" * 64}, "checksum"),
            ({"repo_id": 99}, "repository ID"),
            ({"query": {**original["query"], "sha": "a" * 40}}, "pinned SHA"),
            ({"data_kind": "collected"}, "data kind"),
        ):
            with self.subTest(change=change), patch("nir_devprofiles.stability.fit_kmeans") as fit:
                errors = io.StringIO()
                path.write_text(json.dumps({**original, **change}))
                with redirect_stderr(errors), self.assertRaises(SystemExit) as failure:
                    main([*self.args, str(self.output)])
                self.assertEqual(failure.exception.code, 1)
                self.assertIn("inconclusive", errors.getvalue())
                self.assertIn(message, errors.getvalue())
                fit.assert_not_called()
                self.assertFalse(self.output.exists())
