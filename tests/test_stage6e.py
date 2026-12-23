"""Invented cases only. These tests never contact GitHub or load any historical archive."""
from copy import deepcopy
from pathlib import Path
from subprocess import CalledProcessError
import tempfile
import unittest
from unittest.mock import patch

from experiments.replication.config import encode
from experiments.replication.synthetic import Fixture, fake_metadata
from experiments.replication.transport import Client, Response
from scripts import reconstruct as rec, reconstruction_checks as checks, verify_derived as derived
from scripts.component_comparison import original_runs, supplement


def transport(case, fixture, change=None):
    def send(url):
        data = fake_metadata(case) if url == case.endpoint else fixture.page(url)
        return Response(200, {}, change(data) if change else data)
    return Client(send)


def packet(case, fixture, cap, client=None, history=None):
    return rec.acquire_case(case, fixture.pin, cap, client or transport(case, fixture),
                            history or (lambda *_: reversed(fixture.lines)), {})


class ReconstructionTests(unittest.TestCase):
    def test_six_case_offline_demo_has_no_implicit_live_transport(self):
        with patch.object(rec, "github_get", side_effect=AssertionError), \
                patch.object(rec, "fetch_history", side_effect=AssertionError), \
                patch.object(rec, "live", side_effect=AssertionError):
            self.assertEqual(rec.demo(), 4)
        self.assertEqual([x[-1] for x in rec.plan()], [10, 10, 100, 100, 100, 100])
        self.assertEqual(sum(2 * (cap + 1) for _, _, cap in rec.plan()), rec.LIMIT)

    def test_authorization_required_before_live_access(self):
        for args in (["live"], ["demo", "--independent-validation-authorized"]):
            with patch("sys.argv", ["reconstruct", *args]), patch("sys.stderr"), \
                    patch.object(rec, "live") as network, self.assertRaises(SystemExit):
                rec.main()
            network.assert_not_called()

    def test_startup_rejects_missing_credential_or_dirty_source_before_reservation(self):
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(rec, "OUT", Path(tmp).resolve() / "attempt") as target, \
                patch.object(rec, "campaign") as campaign, patch.object(rec, "subprocess") as git:
            for dirty, value in ((False, None), (False, "  "), (True, "fixture")):
                with self.subTest(dirty=dirty, supplied=bool(value)), \
                        patch.dict(rec.os.environ, {}, clear=True), \
                        self.assertRaisesRegex(ValueError, "clean checkout and a token"):
                    if value is not None:
                        rec.os.environ["GITHUB_TOKEN"] = value
                    rec.live({"dirty": dirty})
            git.run.assert_not_called()
            campaign.assert_not_called()
            self.assertFalse(target.exists())

    def test_startup_requires_private_unused_output_and_verified_trust(self):
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(rec, "OUT", Path(tmp).resolve() / "attempt") as target, \
                patch.dict(rec.os.environ, {"GITHUB_TOKEN": "fixture"}), \
                patch.object(rec, "subprocess") as git, patch.object(rec, "verified_context") as tls, \
                patch.object(rec, "campaign", return_value=0) as campaign:
            source = {"dirty": False}
            for ignored, tracked in ((False, False), (True, True)):
                git.run.return_value.returncode = 0 if ignored else 1
                git.check_output.return_value = b"tracked" if tracked else b""
                with self.assertRaisesRegex(ValueError, "must be ignored"):
                    rec.live(source)
            tls.assert_not_called()
            git.check_output.return_value = b""
            tls.side_effect = ValueError("untrusted")
            with self.assertRaisesRegex(ValueError, "untrusted"):
                rec.live(source)
            campaign.assert_not_called()
            tls.side_effect = None
            self.assertEqual(rec.live(source), 0)
            self.assertEqual(campaign.call_args.args[0].total, 0)
            self.assertEqual(campaign.call_args.args[1:], (rec.fetch_history, source, target))
            target.mkdir()
            with self.assertRaisesRegex(ValueError, "already reserved"):
                rec.live(source)
            campaign.assert_called_once()

    def test_source_and_manifest_drift_stop_before_network(self):
        with patch.object(checks, "provenance", return_value={}), \
                patch.object(checks, "fingerprints", return_value={}), \
                self.assertRaisesRegex(ValueError, "Frozen sources"):
            checks.check_sources()
        with patch.object(checks, "provenance", return_value={}), \
                patch.object(checks, "read", return_value={"pins": {}}), \
                self.assertRaisesRegex(ValueError, "manifest"):
            checks.check_sources()

    def test_two_caps_pagination_and_exclusions(self):
        for case, _, cap in rec.plan()[1:3]:
            fx = Fixture(52)
            client = transport(case, fx)
            records, audits = rec.validate(case, fx.pin, cap, packet(case, fx, cap, client))
            self.assertEqual(client.total, 6)
            for w in rec.WINDOWS:
                self.assertEqual(audits[w]["pages_fetched"], 2)
                self.assertEqual(audits[w]["counts"]["bot"], 1)
                self.assertEqual(audits[w]["counts"]["unlinked_author"], 1)
                self.assertEqual(len(records[w]), 104)

    def test_metadata_change_or_terminal_throttle_does_not_retry(self):
        for case, _, cap in rec.plan()[1:3]:
            fx = Fixture()
            for client in (transport(case, fx, lambda data: dict(data, default_branch="changed")),
                           Client(lambda _: Response(429, {"Retry-After": "60"}))):
                with self.assertRaisesRegex(ValueError, "Incomplete"):
                    packet(case, fx, cap, client)
                self.assertEqual(client.total, 1)

    def test_budget_and_full_last_page(self):
        case, _, cap = rec.plan()[0]
        fx = Fixture()
        client = transport(case, fx)
        client.total = rec.LIMIT
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            packet(case, fx, cap, client)
        self.assertEqual(client.total, rec.LIMIT)
        client = Client(lambda url: Response(200, {}, fake_metadata(case)
                        if url == case.endpoint else [fx.rows["w1"][0]] * 100))
        with self.assertRaisesRegex(ValueError, "truncated"):
            packet(case, fx, cap, client)
        self.assertEqual(client.total, 11)

    def test_complete_graph_and_digest_include_excluded_accounts(self):
        case, _, cap = rec.plan()[2]
        fx = Fixture()
        with self.assertRaisesRegex(ValueError, "graph"):
            packet(case, fx, cap, history=lambda *_: reversed(fx.lines[1:]))
        fx.rows["w1"].pop()  # remove the unlinked event only
        attempt = packet(case, fx, cap)
        with self.assertRaisesRegex(ValueError, "coverage"):
            rec.validate(case, fx.pin, cap, attempt)

    def test_parent_count_and_timestamp_checked_before_identity_exclusions(self):
        case, _, cap = rec.plan()[0]
        for field in ("parents", "timestamp"):
            fx = Fixture()
            row = fx.rows["w1"][-1]
            if field == "parents":
                row["parents"] = []
            else:
                row["commit"]["committer"]["date"] = "2026-06-05T00:00:00Z"
            with self.assertRaisesRegex(ValueError, "Git commit mismatch"):
                packet(case, fx, cap)

    def test_pin_record_and_receipt_changes_rejected(self):
        case, _, cap = rec.plan()[1]
        fx = Fixture()
        saved = packet(case, fx, cap)
        for field in ("pin", "records", "receipt"):
            attempt = deepcopy(saved)
            if field == "pin":
                attempt["windows"]["w1"]["manifest"]["query"]["sha"] = "0" * 40
            elif field == "records":
                attempt["windows"]["w1"]["records"][0]["author_id"] += 1
            else:
                attempt["events"]["w2"].pop()
            with self.assertRaises(ValueError):
                rec.validate(case, fx.pin, cap, attempt)

    def test_signature_binds_matching_but_excludes_identifiers(self):
        case, _, cap = rec.plan()[0]
        fx = Fixture()
        w, _ = rec.validate(case, fx.pin, cap, packet(case, fx, cap))
        first = checks.retained_signature({"test": w})
        for rows in w.values():
            rows.reverse()
            for row in rows:
                row["author_id"] += 1000
        self.assertEqual(first, checks.retained_signature({"test": w}))
        w["w2"][0]["author_id"] = 4000
        self.assertNotEqual(first, checks.retained_signature({"test": w}))

    def test_sealed_synthetic_campaign_replay_and_reference_drift(self):
        # Build a self-contained synthetic release, including a nonconstant C/D after filtering.
        from experiments.replication.analysis import tally
        from nir_devprofiles.github_api import utc_instant
        from scripts import stage6d

        specs, fixtures, raw, original, replication, supplement_ref = [], {}, {}, {}, {}, {}
        files = {rec.EXP / "stage5b_v1.json": {"cases": []},
                 rec.EXP / "stage5c/coverage.json": {}, rec.EXP / "stage6b3b/coverage.json": {"cases": {}}}
        for i, (case, _, cap) in enumerate(rec.plan()):
            fx = Fixture(12, 1000 * i)
            for w in rec.WINDOWS:
                row = fx.rows[w][7]
                row["commit"]["committer"]["date"] = fx.rows[w][6]["commit"]["committer"]["date"]
                for pos, entry in enumerate(fx.lines):
                    if entry.split()[1] == row["sha"]:
                        sec = int(utc_instant(row["commit"]["committer"]["date"]).timestamp())
                        fx.lines[pos] = f"{sec} " + entry.split(" ", 1)[1]
            specs.append((case, fx.pin, cap))
            fixtures[case] = fx
            attempt = packet(case, fx, cap)
            raw[case.repo], audits = rec.validate(case, fx.pin, cap, attempt)
            runs, baseline = original_runs(case.repo_id, raw[case.repo])
            supplement_ref[case.repo] = supplement(runs, raw[case.repo])
            if case.repo in rec.FIRST:
                original[case.repo] = baseline
                files[rec.EXP / "stage5c" / (case.name + ".json")] = dict(
                    runs["primary"].report, data_kind="collected")
                files[rec.EXP / "stage5c/coverage.json"][case.name] = {
                    "total_reachable_commits": len(fx.lines),
                    **{w: {"commits_before_identity_filter": len(fx.rows[w])} for w in rec.WINDOWS}}
                windows = {}
                for w, audit in audits.items():
                    stats = dict(audit)
                    stats.pop("verified")
                    stats["excluded"] = dict(stats.pop("counts"))
                    stats["retained"] = stats["excluded"].pop("retained")
                    windows[w] = stats
                files[rec.EXP / "stage5b_v1.json"]["cases"].append({"repo": case.repo, "windows": windows})
            else:
                replication[case.repo] = dict(baseline, status="evaluated", audits=audits)
                files[rec.EXP / "stage6b3b/coverage.json"]["cases"][case.repo] = {
                    "reachable": len(fx.lines),
                    "windows": {w: dict(audits[w], git_pre_exclusion=len(fx.rows[w])) for w in rec.WINDOWS}}
        extension = dict(protocol="E1.0", synthetic=False, cases=replication,
                         primary_tally=tally(replication))
        original_ref = {"protocol": "1.0", "cases": original}
        files[rec.MANIFEST] = {"retained_signature": checks.retained_signature(raw)}
        files[rec.EXP / "stage6d/results.json"] = {"cases": supplement_ref}

        def send(url):
            for case, fx in fixtures.items():
                if url.startswith(case.endpoint):
                    data = fake_metadata(case) if url == case.endpoint else fx.page(url)
                    return Response(200, {}, data)
            self.fail("Unexpected fixture request")

        def load(path):
            return files[path] if path in files else checks.read(path)

        source = {"code_revision": "synthetic", "source_sha256": {}, "dependencies": {}}
        refs = {stage6d.ORIGINAL: original_ref, stage6d.RESULTS: stage6d.public_copy(extension)}
        with tempfile.TemporaryDirectory() as tmp, patch.object(rec, "plan", return_value=specs), \
                patch.object(rec, "read", side_effect=load), \
                patch.object(stage6d, "read", side_effect=refs.__getitem__), \
                patch.object(stage6d, "RAW_E1", checks.fingerprint(extension)):
            path = Path(tmp).resolve() / "synthetic"
            self.assertEqual(rec.campaign(Client(send), lambda c, _: reversed(fixtures[c].lines),
                                          source, path), 24)
            self.assertEqual(rec.replay_private(path, source), 24)
            files[rec.MANIFEST]["retained_signature"] = "different"
            with self.assertRaisesRegex(ValueError, "receipt"):
                rec.replay_private(path, source)
            with self.assertRaisesRegex(ValueError, "signature"):
                rec.reconstruct({c.repo: load(path / "inputs" / (c.name + ".json"))
                                 for c, _, _ in specs})
            files[rec.MANIFEST]["retained_signature"] = checks.retained_signature(raw)
            (path / "inputs/flask.json").write_bytes(b"corrupt")
            with self.assertRaisesRegex(ValueError, "inventory"):
                rec.replay_private(path, source)

    def test_git_failure_after_both_windows_preserves_events_and_stops_before_scoring(self):
        case, _, cap = rec.plan()[0]
        fixture = Fixture()
        client = transport(case, fixture)
        history_calls = []

        def failed_history(case, pin):
            history_calls.append((case, pin))
            raise CalledProcessError(1, ["git", "fetch"], stderr=b"private diagnostics")

        specs = [(case, fixture.pin, cap), rec.plan()[1]]
        with tempfile.TemporaryDirectory() as temp, patch.object(rec, "plan", return_value=specs), \
                patch.object(rec, "replay_private") as scoring:
            path = Path(temp) / "attempt"
            with self.assertRaisesRegex(ValueError, "pinned history"):
                rec.campaign(client, failed_history, {"code_revision": "fixture"}, path)
            self.assertEqual(history_calls, [(case, fixture.pin)])
            self.assertEqual({p.name for p in path.iterdir()}, {"start.json", "failure.json"})
            audit = rec.read(path / "failure.json")
            self.assertEqual((audit["case"], audit["exception"]), (case.repo, "CalledProcessError"))
            self.assertEqual(audit["requests"], client.total)
            self.assertEqual([[e["request"] for e in audit["events"][w]] for w in rec.WINDOWS],
                             [[1, 2], [3, 4]])
            self.assertNotIn("private diagnostics", str(audit))
            self.assertNotIn("author_id", str(audit))
            scoring.assert_not_called()

    def test_failure_is_preserved_and_no_restart(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "attempt"
            client = Client(lambda _: Response(403, {}, {"secret": "never saved"}))
            with self.assertRaisesRegex(ValueError, "stopped"):
                rec.campaign(client, None, {"code_revision": "fixture"}, path)
            audit = rec.read(path / "failure.json")
            self.assertEqual(audit["requests"], 1)
            self.assertNotIn("never saved", str(audit))
            with self.assertRaises(FileExistsError):
                rec.campaign(client, None, {}, path)
            self.assertEqual(client.total, 1)


class DerivedTests(unittest.TestCase):
    def setUp(self):
        case, _, cap = rec.plan()[1]
        fx = Fixture()
        self.windows, _ = rec.validate(case, fx.pin, cap, packet(case, fx, cap))
        self.repo_id = case.repo_id

    def test_random_keys_never_determine_fit_order(self):
        runs, _ = original_runs(self.repo_id, self.windows)
        expected = supplement(runs, self.windows)
        a, b = [derived.derive(self.windows) for _ in range(2)]
        self.assertNotEqual(a, b)
        for candidate in (a, b):
            self.assertNotIn(b"author_id", encode(candidate))
            self.assertNotIn(b"sha", encode(candidate))
            derived.verify_candidate(candidate, runs, expected)
        a["w1"].reverse()
        with self.assertRaises(ValueError):
            derived.verify_candidate(a, runs, expected)

    def test_merged_dates_and_absence(self):
        first = self.windows["w1"][0]
        first["parent_count"] = 2
        candidate = derived.derive(self.windows)
        key = candidate["w1"][0][0]
        filtered = derived.restore(candidate, True)
        self.assertNotIn(key, filtered["w1"])
        self.assertIn(key, filtered["w2"])
        self.assertEqual(max(r["D"] for r in filtered["w1"].values()), 2)
        candidate["w2"][0] = (key, 3, 3, 0, 1)
        with self.assertRaises(ValueError):
            derived.restore(candidate, True)

    def test_duplicate_keys_rejected(self):
        candidate = derived.derive(self.windows)
        candidate["w1"].append(candidate["w1"][0])
        with self.assertRaises(ValueError):
            derived.restore(candidate, False)
