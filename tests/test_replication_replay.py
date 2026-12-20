"""Independent local Git, archive and frozen-model checks. Synthetic data only."""
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
from random import Random
import tempfile
import unittest
from unittest.mock import patch

from sklearn.metrics import adjusted_rand_score

from experiments.replication.acquire import capture
from experiments.replication.analysis import compare, exact_ari, partial, tally, verified_agreement
from experiments.replication.config import (
    BOUNDS, CASES, PROTOCOL_HASH, REVISION, WINDOWS, encode, private_path, read, seal,
)
from experiments.replication.history import git, inspect_history, local_history, sha_digest, tip_record
from experiments.replication.replay import replay
from experiments.replication.synthetic import Fixture, Synthetic
from experiments.replication.transport import Client
from experiments.replication.verify import check_window, checked_run, validate_case
from experiments.stage5b_validate import BOUNDS as ORIGINAL
from experiments.stage6a.sensitivity import analyze
from nir_devprofiles.github_api import utc_instant


CASE = CASES[0]
SOURCE = dict(protocol="E1.0", reviewed_revision=REVISION, protocol_sha256=PROTOCOL_HASH,
              source_sha256={"synthetic": "test"}, dependencies={})


def synthetic_windows(n=12):
    f = Fixture(n)
    return {w: [dict(repo_id=CASE.repo_id, author_id=r["author"]["id"], sha=r["sha"],
                     committed_at=r["commit"]["committer"]["date"], parent_count=len(r["parents"]))
                for r in f.rows[w][:-2]] for w in WINDOWS}


class HistoryTests(unittest.TestCase):
    def test_digest_is_canonical_and_includes_final_newline(self):
        expected = ("a" * 40 + "\n" + "b" * 40 + "\n").encode()
        self.assertEqual(sha_digest(["B" * 40, "a" * 40, "b" * 40]),
                         {"count": 2, "sha256": sha256(expected).hexdigest()})

    def test_no_date_pruning_at_boundaries_or_out_of_order_history(self):
        a, b, c = ("a" * 40, "b" * 40, "c" * 40)
        start, middle, end = [int(utc_instant(t).timestamp()) for t in BOUNDS]
        lines = [f"{middle} {a} {b}", f"{end} {b} {c}", f"{start} {c}"]
        proof = inspect_history(lines, a, {})
        self.assertEqual(proof["windows"], {"w1": sha_digest([c]), "w2": sha_digest([a])})
        for broken in (lines[1:], lines[:-1], lines + lines[-1:], [f"0 {a} {a}"]):
            with self.assertRaises(ValueError):
                inspect_history(broken, a, {})
        with self.assertRaisesRegex(ValueError, "commit mismatch"):
            inspect_history(lines, a, {"w2": {a: dict(committed_at=BOUNDS[1], parent_count=0)}})

    def test_real_git_walk_of_an_invented_local_dag(self):
        # Write synthetic commit objects directly, with no remotes or real identities.
        with tempfile.TemporaryDirectory() as tmp:
            git("init", "--bare", "--quiet", tmp)

            def commit(date, parents):
                tree = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
                identity = f"Fixture <synthetic@example.invalid> {int(utc_instant(date).timestamp())} +0000"
                raw = f"tree {tree}\n" + "".join(f"parent {p}\n" for p in parents)
                raw += f"author {identity}\ncommitter {identity}\n\nfixture\n"
                return git("--git-dir", tmp, "hash-object", "-t", "commit", "-w", "--stdin",
                           stdin=raw.encode()).strip()

            first = commit(BOUNDS[0], [])
            second = commit(BOUNDS[1], [first])
            pin = commit(BOUNDS[2], [first, second])
            proof = inspect_history(local_history(tmp, pin), pin, {})
            self.assertEqual(proof["reachable"], 3)
            self.assertEqual(proof["windows"]["w2"], sha_digest([second]))
            (Path(tmp) / "shallow").write_text(second + "\n", encoding="ascii")
            with self.assertRaisesRegex(ValueError, "Shallow"):
                local_history(tmp, pin)

    def test_pin_must_be_full_and_match_symbolic_head(self):
        valid = Synthetic().observe(CASE)
        for text in (valid.replace("main", "other"), valid.splitlines()[1], valid + "extra\n",
                     valid.replace("0000", ""), valid.replace("\tHEAD", "\tother")):
            with self.assertRaises(ValueError):
                tip_record(CASE, text)


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "input"
        self.out = self.root.parent / "output"
        self.case = self.root / CASE.name
        fixture = Synthetic()
        guard = patch("socket.create_connection", side_effect=AssertionError("network"))
        guard.start()
        self.addCleanup(guard.stop)
        self.run = capture(self.root, Client(fixture.send), fixture.observe, fixture.history,
                           SOURCE, synthetic=True)

    def test_four_case_offline_driver_and_private_audits(self):
        self.assertEqual(BOUNDS, ORIGINAL)
        self.assertEqual(self.run["requests"], 20)
        self.assertEqual([c.repo_id for c in CASES], [4164482, 858127, 908607, 843222])
        receipt = replay(self.root, self.out, SOURCE, synthetic=True)
        self.assertEqual(receipt["exit_code"], 0)
        first = (self.out / "first/aggregates.json").read_bytes()
        self.assertEqual(first, (self.out / "second/aggregates.json").read_bytes())
        self.assertEqual(receipt["aggregate_sha256"], sha256(first).hexdigest())
        report = json.loads(first)
        self.assertTrue(report["synthetic"])
        self.assertEqual(report["primary_tally"], dict(planned=4, eligible=2, ties=2, kmeans=0,
                                                      volume=0, inconclusive=2))
        for field in (b"author_id", b"login", b"committed_at", b"sha256", b"advertisement"):
            self.assertNotIn(field, first)
        self.assertIn(b"author_id", (self.out / "first/django.private.json").read_bytes())
        with self.assertRaises(FileExistsError):
            replay(self.root, self.out, SOURCE, synthetic=True)

    def test_private_paths_and_study_provenance(self):
        for name in ("/outside", "../archive", "a\\b", ".", "a/b"):
            with self.assertRaises(ValueError):
                private_path(name)
        with self.assertRaises(ValueError):
            checked_run(self.root, SOURCE, False)
        for field in SOURCE:
            with self.assertRaises(ValueError):
                checked_run(self.root, dict(SOURCE, **{field: "changed"}), True)
        (self.root / "run.json").write_bytes(b"{}")
        with self.assertRaisesRegex(ValueError, "checksum"):
            checked_run(self.root, SOURCE, True)

    def test_mutated_archive_cannot_affect_other_cases(self):
        (self.case / "w1-1/records.jsonl").write_bytes(b"changed")
        receipt = replay(self.root, self.out, SOURCE, synthetic=True)
        self.assertEqual(receipt["invalid_cases"], [CASE.repo])
        self.assertEqual(receipt["exit_code"], 1)
        reports = read(self.out / "first/aggregates.json")["cases"]
        self.assertNotIn("primary", reports[CASE.repo])
        self.assertEqual(reports[CASES[1].repo]["status"], "evaluated")

    def test_change_during_analysis_blocks_release(self):
        def mutate(case, windows):
            (self.case / "w1-1/records.jsonl").write_bytes(b"changed")
            return compare(case, windows)

        with patch("experiments.replication.replay.compare", side_effect=mutate):
            with self.assertRaisesRegex(ValueError, "inventory mismatch"):
                replay(self.root, self.out, SOURCE, synthetic=True)
        self.assertFalse((self.out / "receipt.json").exists())

    def test_incomplete_history_and_changed_pin_refuse_scoring(self):
        (self.case / "history.json").unlink()
        (self.case / "checksums.json").unlink()
        windows, _, reasons = validate_case(self.case, CASE, seal(self.case))
        self.assertFalse(windows)
        self.assertEqual(len(reasons), 2)
        tip = read(self.case / "tip.json")
        (self.case / "tip.json").write_bytes(encode(dict(tip, sha="a" * 40)))
        (self.case / "checksums.json").unlink()
        with self.assertRaisesRegex(ValueError, "tip"):
            validate_case(self.case, CASE, seal(self.case))

    def test_query_page_counts_and_independent_digest_are_enforced(self):
        manifest = read(self.case / "w1-1/manifest.json")
        proof = read(self.case / "history.json")
        content = (self.case / "w1-1/records.jsonl").read_bytes()
        for changed in ({"repo_id": 1}, {"page_limit": 10}, {"pages_fetched": 2},
                        {"coverage": "possibly_truncated"}, {"received": 1},
                        {"query": dict(manifest["query"], sha="b" * 40)},
                        {"query": dict(manifest["query"], since=BOUNDS[0])},
                        {"snapshot_sha256": "wrong"}, {"start_utc": BOUNDS[1]},
                        {"before_exclusions": dict(manifest["before_exclusions"], sha256="wrong")}):
            with self.subTest(field=next(iter(changed))), self.assertRaises(ValueError):
                check_window(CASE, "w1", proof["pin"], dict(manifest, **changed), content, proof, 2)

    def test_invalid_retained_rows_even_with_new_snapshot_hash(self):
        manifest = read(self.case / "w1-1/manifest.json")
        proof = read(self.case / "history.json")
        rows = [json.loads(line) for line in (self.case / "w1-1/records.jsonl").read_bytes().splitlines()]
        for changed in ({"author_id": True}, {"author_type": "Bot"}, {"committed_at": BOUNDS[1]},
                        {"repo_id": 123}, {"parent_count": -1}, {"sha": rows[1]["sha"]},
                        {"login": "unexpected"}):
            content = encode(dict(rows[0], **changed)) + b"".join(map(encode, rows[1:]))
            m = dict(manifest, snapshot_sha256=sha256(content).hexdigest())
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                check_window(CASE, "w1", proof["pin"], m, content, proof, 2)


class ModelTests(unittest.TestCase):
    def test_exact_ari_matches_independent_pair_count_and_sklearn(self):
        rng = Random(42)
        for n in range(10, 51):
            left = [0, 0, 1, 1] + [rng.randrange(2) for _ in range(n - 4)]
            right = [0, 1, 0, 1] + [rng.randrange(2) for _ in range(n - 4)]
            pairs = set(combinations(range(n), 2))
            a, b = [{(i, j) for i, j in pairs if side[i] == side[j]} for side in (left, right)]
            expected = Fraction(len(a) * len(b), len(pairs))
            ref = (len(a & b) - expected) / (Fraction(len(a) + len(b), 2) - expected)
            result = verified_agreement(left, right)
            self.assertEqual(ref, exact_ari(result["transitions"]))
            self.assertEqual(float(ref), adjusted_rand_score(left, right))
        self.assertEqual(exact_ari([[2, 0], [5, 3]]), Fraction(-44, 331))
        self.assertEqual(exact_ari([[0, 4999], [5000, 0]]), 1)

    def test_no_pair_materialization_or_scoring_below_gates(self):
        with patch("nir_devprofiles.stability.adjusted_rand_score", side_effect=AssertionError):
            for left, right in (([0, 1] * 4, [0, 1] * 4), ([0, 1] * 5, [0] * 9 + [1])):
                result = verified_agreement(left, right)
                self.assertIsNone(exact_ari(result["transitions"]))
                self.assertNotIn("ari", result)
        with patch("experiments.stage5c_verify.combinations", side_effect=AssertionError):
            result = verified_agreement([0, 1] * 4999, [1, 0] * 4999)
            self.assertEqual(result["ari"], 1)
        with patch("nir_devprofiles.stability.adjusted_rand_score", return_value=0):
            with self.assertRaisesRegex(ValueError, "ARI mismatch"):
                verified_agreement([0, 1] * 5, [0, 1] * 5)

    def test_parity_and_no_w2_leakage_across_all_sensitivities(self):
        windows = synthetic_windows()
        original = deepcopy(windows)
        reference = analyze(CASE.repo_id, windows)
        with patch("experiments.stage5c_verify.combinations", side_effect=AssertionError):
            report, private = compare(CASE, windows)
            self.assertEqual(reference, report)
            self.assertEqual(windows, original)
            missing, _ = compare(CASE, dict(windows, w2=[]))
        self.assertEqual(report["initialization"], missing["initialization"])
        self.assertEqual(report["initialization"]["valid"], 10)
        for key in ("primary", "merge_excluded"):
            for field in ("w1_cutoff", "w1", "kmeans"):
                self.assertEqual(report[key][field], missing[key][field])
            self.assertNotIn("kmeans_minus_volume", missing[key]["temporal"])
        self.assertTrue(all(r["M"] == 0 for r in private["merge_excluded"]["w1"]))

    def test_filtered_attrition_and_intersection_recheck(self):
        windows = synthetic_windows(10)
        windows["w2"][0]["parent_count"] = 2
        report, _ = compare(CASE, windows)
        self.assertEqual(report["primary"]["temporal"]["kmeans_minus_volume"], 0)
        self.assertEqual(report["common_returners"]["accounts"], 9)
        self.assertEqual(report["common_returners"]["lost_from_primary"], 1)
        for key in ("primary", "merge_excluded"):
            self.assertNotIn("kmeans_minus_volume", report["common_returners"][key])
        self.assertNotIn("kmeans_minus_volume", report["merge_excluded"]["temporal"])

    def test_verified_w1_only_can_support_initialization(self):
        rows = synthetic_windows()
        w1, _ = partial(CASE, {"w1": rows["w1"]})
        self.assertEqual(w1["initialization"]["valid"], 10)
        self.assertEqual(w1["w1_cutoff"], 1)
        self.assertEqual(w1["w1"]["kmeans_groups"][0]["accounts"], 6)
        self.assertNotIn("primary", w1)
        w2, _ = partial(CASE, {"w2": rows["w2"]})
        self.assertNotIn("initialization", w2)
        self.assertIsNone(w2["w2"]["groups"])

    def test_tally_only_eligible_primary_with_exact_direction(self):
        a = verified_agreement([0, 1] * 5, [0, 1] * 5)
        b = verified_agreement([0, 1] * 5, [0] * 5 + [1] * 5)
        entries = {"incomplete": {"merge_excluded": {"temporal": {"kmeans_minus_volume": 1}}}}
        for i, (k, v) in enumerate(((a, a), (a, b), (b, a))):
            entries[i] = {"primary": {"temporal": {"kmeans": k, "volume": v,
                                                   "kmeans_minus_volume": k["ari"] - v["ari"]}}}
        self.assertEqual(tally(entries), dict(planned=4, eligible=3, kmeans=1, volume=1, ties=1,
                                               inconclusive=1))
