import csv
import hashlib
import io
import json
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

from nir_devprofiles.__main__ import main
from nir_devprofiles.github_api import GitHubAPIError


class CliTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.data = self.root / "data"
        self.enterContext(patch("nir_devprofiles.__main__.DATA_DIR", self.data))
        self.enterContext(redirect_stdout(io.StringIO()))
        self.enterContext(redirect_stderr(io.StringIO()))
        self.snapshot = self.data / "fixture.jsonl"
        self.manifest = self.data / "fixture.manifest.json"
        self.csv = self.data / "features.csv"
        self.pin = "e" * 40
        self.args = ["collect", "--repo", "example/fixture", "--sha", self.pin,
                     "--since", "2026-01-01T00:00:00Z", "--until", "2026-01-02T00:00:00Z",
                     "--per-page", "1", "--out", str(self.snapshot)]
        self.feature_args = ["features", "--input", str(self.snapshot), "--out", str(self.csv)]
        self.fetch = self.enterContext(patch("nir_devprofiles.github_api.fetch_json", side_effect=self.reply))

    def reply(self, url):
        if not urlsplit(url).query:
            return {"id": 777, "default_branch": "main", "private": False}
        params = parse_qs(urlsplit(url).query)
        self.assertEqual(params["sha"], [self.pin])
        if params["page"] == ["2"]:
            return []
        return [{"sha": "1" * 40, "author": {"id": 123, "login": "secret-login", "type": "User"},
                 "commit": {"author": {"date": "2025-12-29T00:00:00Z", "name": "secret-name"},
                            "committer": {"date": "2026-01-01T00:00:00Z"}, "message": "secret-message"},
                 "parents": []}]

    def test_round_trip_replay_and_hashes(self):
        self.assertEqual(main(self.args), 0)
        manifest = json.loads(self.manifest.read_bytes())
        self.assertEqual(manifest["snapshot_sha256"], hashlib.sha256(self.snapshot.read_bytes()).hexdigest())
        self.assertEqual(manifest["coverage"], "complete")
        self.assertIn("collector_revision", manifest)
        self.assertEqual(main(self.feature_args), 0)
        self.assertEqual(main([*self.feature_args[:-1], str(self.data / "replay.csv")]), 0)
        self.assertEqual(self.csv.read_bytes(), (self.data / "replay.csv").read_bytes())
        audit = json.loads(self.csv.with_suffix(".audit.json").read_bytes())
        self.assertEqual(audit["features_sha256"], hashlib.sha256(self.csv.read_bytes()).hexdigest())
        self.assertEqual(audit["snapshot_sha256"], manifest["snapshot_sha256"])
        row, = csv.DictReader(self.csv.read_text().splitlines())
        self.assertEqual((row["repo_id"], row["author_id"], row["observed_active_days"]), ("777", "123", "1"))
        for artifact in self.data.iterdir():
            self.assertNotIn("secret-", artifact.read_text())

    def test_failed_second_page_saves_audit_and_blocks_features(self):
        self.fetch.side_effect = [self.reply("https://example.invalid"),
                                  self.reply(f"https://example.invalid?sha={self.pin}&page=1"),
                                  GitHubAPIError("GitHub returned HTTP 403")]
        self.assertEqual(main(self.args), 1)
        meta = json.loads(self.manifest.read_bytes())
        self.assertEqual((meta["coverage"], meta["received"], meta["counts"]["retained"]), ("failed", 1, 1))
        with self.assertRaises(SystemExit):
            main(self.feature_args)
        self.assertFalse(self.csv.exists())

    def test_cap_blocks_features(self):
        self.assertEqual(main([*self.args, "--max-pages", "1"]), 1)
        with self.assertRaises(SystemExit):
            main(self.feature_args)
        self.assertFalse(self.csv.exists())

    def test_mismatched_checksum_blocks_features(self):
        main(self.args)
        self.snapshot.write_bytes(b"")
        with self.assertRaises(SystemExit):
            main(self.feature_args)
        self.assertFalse(self.csv.exists())

    def test_unreconciled_manifest_blocks_features(self):
        main(self.args)
        meta = json.loads(self.manifest.read_bytes())
        meta["received"] += 1
        self.manifest.write_text(json.dumps(meta))
        with self.assertRaises(SystemExit):
            main(self.feature_args)
        self.assertFalse(self.csv.exists())

    def test_legacy_input_requires_recollection(self):
        self.data.mkdir()
        self.snapshot.write_text('{"author_login": "old"}')
        with self.assertRaises(SystemExit):
            main(self.feature_args)
        self.assertFalse(self.csv.exists())

    def test_refuses_paths_outside_data(self):
        outside = self.root / "outside.jsonl"
        with self.assertRaises(SystemExit):
            main([*self.args[:-1], str(outside)])
        self.fetch.assert_not_called()
        self.assertFalse(outside.exists())

    def test_existing_snapshot_is_preserved(self):
        main(self.args)
        saved = self.snapshot.read_bytes(), self.manifest.read_bytes()
        with self.assertRaises(SystemExit):
            main(self.args)
        self.assertEqual(saved, (self.snapshot.read_bytes(), self.manifest.read_bytes()))
