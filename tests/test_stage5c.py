"""Synthetic regression checks for the independent primary report audit."""
from fractions import Fraction
import unittest
from unittest.mock import patch

from experiments.stage5c_verify import check_temporal, labels, measures


class PrimaryAuditTests(unittest.TestCase):
    def test_pair_count_reproduces_negative_agreement_and_detects_wrong_table(self):
        left = dict(enumerate([0] * 6 + [1] * 6))
        right = dict(enumerate([0, 1] * 6))
        report = {"transitions": [[3, 3], [3, 3]], "paired_totals": {"w1": [6, 6], "w2": [6, 6]},
                  "status": "evaluated", "ari": -0.1}
        self.assertEqual(check_temporal(left, right, range(12), report), Fraction(-1, 10))
        with self.assertRaisesRegex(ValueError, "transition"):
            check_temporal(left, right, range(12), dict(report, transitions=[[2, 4], [4, 2]]))
        with self.assertRaisesRegex(ValueError, "ARI mismatch"):
            check_temporal(left, right, range(12), dict(report, ari=0))

    def test_no_pair_scoring_for_sparse_or_singleton_partitions(self):
        for n, low in ((9, 4), (10, 1)):
            accounts = dict(enumerate([0] * low + [1] * (n - low)))
            report = {"transitions": [[low, 0], [0, n - low]],
                      "paired_totals": {"w1": [low, n - low], "w2": [low, n - low]},
                      "status": "inconclusive"}
            with self.subTest(n=n), patch("experiments.stage5c_verify.combinations") as pairs:
                self.assertIsNone(check_temporal(accounts, accounts, range(n), report))
                with self.assertRaisesRegex(ValueError, "sparse"):
                    check_temporal(accounts, accounts, range(n), dict(report, ari=1))
                pairs.assert_not_called()

    def test_one_w1_account_cannot_borrow_variation_from_w2(self):
        row = dict(repo_id=9, author_id=1, committed_at="2000-01-01T00:00:00Z", parent_count=1)
        first = measures([row])
        second = measures([row, dict(row, parent_count=2), dict(row, author_id=2)])
        self.assertEqual(second[9, 1], {"C": 2, "D": 1, "C/D": 2, "M": 1})
        report = {"w1_cutoff": None, "kmeans": {"w1_fit": None}}
        self.assertEqual(labels(first, second, report), {})

    def test_rounded_centroid_tie_is_flagged_instead_of_guessing_an_assignment(self):
        first = {0: {"C": 1, "D": 1, "C/D": 1}, 1: {"C": 4, "D": 1, "C/D": 4}}
        second = {2: {"C": 2, "D": 1, "C/D": 2}}
        fit = {"log_features": ["C/D"], "means": [0.69314718056], "population_sd": [0.69314718056],
               "standardized_centroids": [[-1.0], [1.0]]}
        with self.assertRaisesRegex(ValueError, "precision"):
            labels(first, second, {"w1_cutoff": 1, "kmeans": {"w1_fit": fit}})

    def test_check_displayed_center_even_when_wrong_coordinate_preserves_labels(self):
        first = {0: {"C": 1, "D": 1, "C/D": 1}, 1: {"C": 4, "D": 4, "C/D": 1}}
        second = {2: {"C": 6, "D": 3, "C/D": 2}}
        fit = {"log_features": ["D"], "means": [0.69314718056], "population_sd": [0.69314718056],
               "standardized_centroids": [[-1.0], [1.0]]}
        report = {"w1_cutoff": 1, "kmeans": {"w1_fit": fit}}
        self.assertEqual(labels(first, second, report)["kmeans"], [{0: 0, 1: 1}, {2: 1}])
        fit["standardized_centroids"][1][0] = 1.1
        with self.assertRaisesRegex(ValueError, "centroid mismatch"):
            labels(first, second, report)
