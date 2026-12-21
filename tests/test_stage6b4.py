"""Synthetic tests for the separate Stage 6B.4 audit and release filter."""
from copy import deepcopy
from fractions import Fraction
import unittest

from scripts.verify_stage6b4 import measures, public_copy, score, table, temporal


class ReplicationAuditTests(unittest.TestCase):
    def test_exact_ratio_and_gates(self):
        matrix = [[2, 3], [3, 2]]
        expected = Fraction(-2, 25)
        self.assertEqual(score(matrix, {"status": "evaluated", "ari": float(expected)}), expected)
        for sparse in ([[4, 0], [1, 4]], [[1, 0], [3, 6]], [[1, 3], [0, 6]]):
            entry = {"status": "inconclusive", "reasons": ["Gate failed"]}
            self.assertIsNone(score(sparse, entry))
            with self.assertRaises(ValueError):
                score(sparse, dict(entry, ari=0))

    def test_temporal_uses_keyed_rows_and_verifies_margins(self):
        rows = {i: {"volume": i % 2, "kmeans": int(i < 4)} for i in range(10)}
        windows = {"w1": rows, "w2": dict(reversed(list(rows.items())))}
        result = {"kmeans_minus_volume": 0}
        for method, counts in [("volume", [5, 5]), ("kmeans", [6, 4])]:
            result[method] = {"transitions": table((r[method], r[method]) for r in rows.values()),
                              "status": "evaluated", "ari": 1.0,
                              "paired_totals": {"w1": counts, "w2": counts}}
        self.assertEqual(temporal(windows, set(rows), result), 0)
        result["volume"]["paired_totals"]["w2"] = [4, 6]
        with self.assertRaises(ValueError):
            temporal(windows, set(rows), result)

    def test_filter_before_counts_and_distinct_dates(self):
        records = [{"author_id": key, "parent_count": parents, "committed_at": f"2026-06-0{d}T12:00:00Z"}
                   for key, parents, d in ((1, 1, 1), (1, 0, 1), (1, 2, 2), (2, 3, 1))]
        self.assertEqual(measures(records, False)[1], {"C": 3, "D": 2, "C/D": 1.5, "M": 1})
        self.assertEqual(measures(records, True), {1: {"C": 2, "D": 1, "C/D": 2, "M": 0}})

    def test_singleton_and_complement_suppression_leave_private_results_intact(self):
        window = {"kmeans_groups": [{"accounts": n, "medians": {"D": n}} for n in (4, 1)],
                  "groups": {}}
        item = {"w1": window, "w2": deepcopy(window),
                "kmeans": {"w1_fit": {"standardized_centroids": [[-1], [4]]}}}
        report = {"cases": {"example": {"primary": item, "merge_excluded": deepcopy(item)}}}
        copy = public_copy(report)
        for case in copy["cases"]["example"].values():
            self.assertIsNone(case["kmeans"]["w1_fit"]["standardized_centroids"])
            self.assertIsNone(case["w1"]["kmeans_groups"][1]["medians"])
            self.assertEqual(case["w1"]["kmeans_groups"][0]["medians"], {"D": 4})
        self.assertEqual(item["w1"]["kmeans_groups"][1]["medians"], {"D": 1})
