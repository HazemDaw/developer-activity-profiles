"""Stage 6D regression tests. No archive or network access."""
from copy import deepcopy
from collections import Counter
from fractions import Fraction
import json
from math import log
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from sklearn.cluster import KMeans

from experiments.replication.analysis import verified_agreement
from experiments.stage6a.sensitivity import Run
from nir_devprofiles.stability import FrozenKMeans
from scripts import component_comparison as cc
from scripts import stage6d, verify_stage6d


def commits(counts, month):
    return [{"repo_id": 9, "author_id": author, "parent_count": 1,
             "sha": f"{month * 10000 + author * 100 + day:040x}",
             "committed_at": f"2026-{month:02}-{day:02}T00:00:00Z"}
            for author, count in enumerate(counts, 1) for day in range(1, count + 1)]


def fixture(n=10):
    counts = [1] * (n // 2) + [4] * (n - n // 2)
    return {"w1": commits(counts, 6), "w2": commits(counts, 8)}


def run_case(data):
    runs, original = cc.original_runs(9, data)
    return cc.supplement(runs, data), original


def assigned(a, b, c):
    def window(i):
        return {(9, j): dict(zip(cc.METHODS.values(), row))
                for j, row in enumerate(zip(a[i], b[i], c[i], strict=True))}
    return Run({"w1": window(0), "w2": window(1)}, None,
               dict.fromkeys(cc.METHODS.values()), {}, verified_agreement)


class ComponentTests(unittest.TestCase):
    def test_log_population_scale_and_settings(self):
        with patch.object(cc, "KMeans", wraps=KMeans) as constructor:
            model, reason = cc.fit_log_volume([{"C": x} for x in (1, 1, 4, 4)])
        self.assertIsNone(reason)
        constructor.assert_called_once_with(n_clusters=2, init="k-means++", n_init=20,
                                            random_state=42, algorithm="lloyd")
        self.assertEqual(model.columns, ("C",))
        self.assertAlmostEqual(model.means[0], log(2))
        self.assertAlmostEqual(model.scales[0], log(2))
        self.assertEqual(model.predict([{"C": c} for c in (1, 4, 1000)]), [0, 1, 1])
        tie = FrozenKMeans(("C",), (0,), (1,), ((-1,), (1,)))
        self.assertEqual(tie.predict([{"C": 1}]), [0])

    def test_w1_all_accounts_order_no_w2_leakage(self):
        data = fixture(12)
        baseline, _ = run_case(data)
        data["w1"].reverse()
        data["w2"] = commits([1] * 10 + [0, 0, 22], 8)
        altered, _ = run_case(data)
        self.assertEqual(altered["primary"]["B_fit"], baseline["primary"]["B_fit"])
        self.assertEqual(altered["initialization_B"], baseline["initialization_B"])
        self.assertEqual(altered["initialization_B"]["accounts"], 12)
        self.assertEqual(altered["primary"]["temporal"]["n"], 10)
        self.assertEqual(altered["primary"]["coverage"]["w2_only"], 1)
        self.assertEqual(altered["primary"]["w2"]["sizes"]["B"], [10, 1])
        self.assertNotIn("ari", altered["primary"]["temporal"]["methods"]["B"])

    def test_constant_volume_can_coexist_with_variable_profile(self):
        data = {"w1": commits([2] * 10, 6), "w2": commits([2] * 10, 8)}
        for rows in data.values():
            for record in rows:
                if record["author_id"] < 6:
                    record["committed_at"] = record["committed_at"].replace("-02T", "-01T")
        result, _ = run_case(data)
        t = result["primary"]["temporal"]
        self.assertFalse(t["differences"])
        self.assertEqual(t["methods"]["C"]["ari"], 1)
        self.assertIsNone(t["methods"]["B"]["transitions"])
        self.assertIn("constant", result["initialization_B"]["reasons"][0])
        self.assertEqual(result["initialization_B"]["valid"], 0)

    def test_no_fit_no_imputed_scores(self):
        data = {"w1": commits([1], 6), "w2": commits([1, 2, 3], 8)}
        result, _ = run_case(data)
        self.assertEqual(result["initialization_B"]["runs"], [])
        self.assertNotIn("B_fit", result["primary"])
        for method in result["common"]["primary"]["methods"].values():
            self.assertTrue(method["reasons"])
            self.assertNotIn("ari", method)

    def test_exact_contrasts_and_negative_scores(self):
        left = [0] * 5 + [1] * 5
        a = (left, left)
        b = (left, [0, 1] * 5)
        c = (left, [0] * 4 + [1] * 6)
        run = assigned(a, b, c)
        report = cc.compare(run, run.returning)
        self.assertLess(report["methods"]["B"]["ari"], 0)
        diffs = {k: Fraction(v["exact"]) for k, v in report["differences"].items()}
        self.assertEqual(diffs["B-A"] + diffs["C-B"], diffs["C-A"])
        self.assertLess(diffs["B-A"], 0)
        self.assertGreater(diffs["C-B"], 0)
        with self.assertRaises(ValueError):
            cc.compare(run, {(10, 1)})

    def test_each_gate_is_independent_and_requires_both_margins(self):
        label = [0] * 8 + [1] * 2
        ok, sparse = (label, label), [0] * 9 + [1]
        for i, contrast in enumerate(("C-B", "C-A", "B-A")):
            for failure in ((label, sparse), (sparse, label)):
                inputs = [ok] * 3
                inputs[i] = failure
                run = assigned(*inputs)
                report = cc.compare(run, run.returning)
                self.assertEqual(set(report["differences"]), {contrast})
                self.assertEqual(report["differences"][contrast]["exact"], "0")
                self.assertNotIn("ari", report["methods"]["ABC"[i]])
                self.assertEqual(cc.compare(run, sorted(run.returning)[1:])["differences"], {})

    def test_filter_attrition_rebuilds_features_no_common_fit(self):
        data = fixture()
        data["w1"][0]["parent_count"] = 2
        data["w2"][-1]["parent_count"] = 3
        copy = deepcopy(data)
        with patch.object(cc, "fit_log_volume", wraps=cc.fit_log_volume) as fit:
            result, original = run_case(data)
        self.assertEqual(fit.call_count, 2)
        self.assertEqual(data, copy)
        self.assertEqual(result["merge_excluded"]["w1"]["accounts"], 9)
        self.assertEqual(result["merge_excluded"]["w2"]["retained"], 24)
        self.assertEqual(result["common"]["lost_from_primary"], 1)
        self.assertEqual(result["common"]["lost_from_excluded"], 0)
        for k in cc.VARIANTS:
            common = result["common"][k]
            self.assertEqual(common["n"], 9)
            self.assertFalse(common["differences"])
            self.assertEqual(common["methods"]["A"], original["common_returners"][k]["volume"])
        self.assertEqual(result["common"]["primary_by_merge_excluded"]["B"]["w1"],
                         [[4, 0], [0, 5]])

    def test_reference_seeds_and_no_merge_identity(self):
        result, _ = run_case(fixture())
        summary = result["initialization_B"]
        self.assertEqual([r["seed"] for r in summary["runs"]], list(range(10)))
        self.assertEqual(summary["valid"], 10)
        self.assertEqual(summary["ari"], {"mean": 1, "min": 1, "max": 1, "population_sd": 0})
        self.assertEqual(result["primary"], result["merge_excluded"])
        self.assertEqual(result["common"]["primary"], result["primary"]["temporal"])

    def test_singleton_seed_gate_and_output_privacy(self):
        data = {"w1": commits([1] * 9 + [8], 6), "w2": commits([1] * 9 + [8], 8)}
        result, _ = run_case(data)
        self.assertEqual(result["initialization_B"]["valid"], 0)
        self.assertTrue(all(r["reasons"] for r in result["initialization_B"]["runs"]))
        self.assertNotIn("B_fit", result["primary"])
        self.assertNotIn("B_medians", result["merge_excluded"]["w1"])
        for field in ("author_id", "repo_id", "sha", "committed_at", "parent_count"):
            self.assertNotIn(f'"{field}"', json.dumps(result))

    def test_ari_audit_rejects_wrong_score(self):
        label = [0] * 5 + [1] * 5
        run = assigned(*[(label, label)] * 3)
        bad = verified_agreement(label, label)
        bad["ari"] = 0.1
        with patch.object(cc, "verified_agreement", return_value=bad):
            with self.assertRaisesRegex(ValueError, "ARI differs"):
                cc.compare(run, run.returning)


class AggregateAuditTests(unittest.TestCase):
    def test_pair_enumeration_is_label_invariant_and_gated(self):
        pair_score = verify_stage6d.pair_score
        self.assertEqual(pair_score([[0, 5], [5, 0]], 10), 1)
        self.assertLess(pair_score([[3, 2], [2, 3]], 10), 0)
        self.assertIsNone(pair_score([[1, 0], [1, 8]], 10))
        self.assertIsNone(pair_score([[4, 0], [0, 5]], 9))
        with self.assertRaisesRegex(ValueError, "Invalid binary"):
            pair_score([[4, 0], [0, 5]], 10)

    def test_rejects_tampered_contrast_and_seed_summary(self):
        case, reference = run_case(fixture())
        t = case["primary"]["temporal"]
        old = reference["primary"]["temporal"]
        verify_stage6d.validate_temporal(t, old, 10, Counter())
        verify_stage6d.validate_seeds(case, Counter())
        t["differences"]["C-B"]["exact"] = "1"
        with self.assertRaisesRegex(ValueError, "contrast"):
            verify_stage6d.validate_temporal(t, old, 10, Counter())
        case["initialization_B"]["ari"]["mean"] = 0.1
        with self.assertRaisesRegex(ValueError, "Seed summary"):
            verify_stage6d.validate_seeds(case, Counter())


class ReplayTests(unittest.TestCase):
    def test_integrity_failure_stops_before_fit(self):
        with patch.object(stage6d, "verify_inputs", side_effect=ValueError("integrity")), \
                patch.object(stage6d, "validated_inputs") as load:
            with self.assertRaisesRegex(ValueError, "integrity"):
                stage6d.replay()
            load.assert_not_called()

    def test_original_mismatch_rechecked_before_any_supplement(self):
        with patch.object(stage6d, "verify_inputs", return_value=1) as audit, \
                patch.object(stage6d, "validated_inputs", return_value={}), \
                patch.object(stage6d, "reproduce", side_effect=ValueError("reference")), \
                patch.object(stage6d, "supplement") as supplement:
            with self.assertRaisesRegex(ValueError, "reference"):
                stage6d.replay()
            self.assertEqual(audit.call_count, 2)
            supplement.assert_not_called()

    def test_post_run_mismatch_rejects_result(self):
        with patch.object(stage6d, "verify_inputs", side_effect=[1, 2]), \
                patch.object(stage6d, "validated_inputs", return_value={}), \
                patch.object(stage6d, "reproduce", return_value={}):
            with self.assertRaisesRegex(ValueError, "changed"):
                stage6d.replay()

    def test_rejects_overwrite_and_wrong_output_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "data/stage6d/out.json"
            target.parent.mkdir(parents=True)
            target.write_bytes(b"keep")
            with patch.object(stage6d, "PROJECT", root), patch.object(stage6d, "replay") as replay:
                for name in (target, root / "data/stage5b-v1/out.json"):
                    with patch.object(stage6d, "data_path", return_value=name), \
                            patch("sys.argv", ["stage6d", "--out", str(name)]):
                        with self.assertRaisesRegex(ValueError, "fresh"):
                            stage6d.main()
                replay.assert_not_called()
            self.assertEqual(target.read_bytes(), b"keep")
