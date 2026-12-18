"""Offline Stage 5B release checks on an invented case only."""
from contextlib import redirect_stdout
from hashlib import sha256
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from experiments.stage5b_validate import BOUNDS, read_tip, summarize_case, verify_window
from nir_devprofiles.__main__ import write_snapshot
from nir_devprofiles.github_api import collect_commit_records


class Stage5BTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(patch("nir_devprofiles.__main__.DATA_DIR", self.root))
        self.enterContext(redirect_stdout(io.StringIO()))
        self.folder = self.root / "example"
        self.folder.mkdir()
        self.repo = "synthetic/example"
        remote = f"https://github.com/{self.repo}.git"
        pin = "f" * 40
        tip = dict(repo=self.repo, canonical=self.repo, repo_id=17, private=False, fork=False,
                   visibility="public", default_branch="main", sha=pin, remote=remote,
                   command=f"git ls-remote --symref {remote} HEAD",
                   advertisement=["ref: refs/heads/main\tHEAD", pin + "\tHEAD"],
                   metadata_retrieved_at="2000-01-01T00:00:00Z", observed_at="2000-01-01T00:00:01Z",
                   extra="private-field")
        (self.folder / "tip.json").write_text(json.dumps(tip))
        for i, authors in enumerate(((101, 101, 102), (101, 103))):
            items = [
                {"sha": f"{100 * i + n:040x}", "author": {"id": author, "type": "User"},
                 "commit": {"committer": {"date": BOUNDS[i]}}, "parents": [{}] * (1 + (n == 0))}
                for n, author in enumerate(authors)
            ]
            replies = iter([dict(id=17, private=False, default_branch="main"), items + items[:1]])
            records, manifest = collect_commit_records(
                self.repo, BOUNDS[i], BOUNDS[i + 1], 10, pinned_sha=pin,
                per_page=100, fetch=lambda url: next(replies))
            write_snapshot(self.folder / f"w{i + 1}.jsonl", records, manifest)

    def test_feature_replay_coverage_and_privacy(self):
        out = self.root / "check"
        report = summarize_case(self.root, out, self.repo)
        first = report["windows"]["w1"]
        self.assertEqual((first["received"], first["excluded"]["duplicate"], first["retained"]), (4, 1, 3))
        self.assertEqual((first["one_commit"], first["repeat_commits"], first["multi_parent_commits"]), (1, 1, 1))
        self.assertEqual(report["accounts"], dict(w1_only=1, w2_only=1, returning=1,
                                                  returning_fraction_w1=0.5, returning_fraction_w2=0.5))
        for key in ("private-field", "author_id", "snapshot_sha256", "author_login", "features_sha256"):
            self.assertNotIn(key, json.dumps(report))
        for w in ("w1", "w2"):
            csv = out / "example" / (w + ".csv")
            self.assertEqual(csv.read_bytes(), csv.with_name(w + "-repeat.csv").read_bytes())

    def test_reject_incomplete_or_mismatched_metadata(self):
        tip = read_tip(self.folder, self.repo)
        path = self.folder / "w1.jsonl"
        meta = path.with_suffix(".manifest.json")
        original = json.loads(meta.read_bytes())
        for change in ({"coverage": "failed"}, {"coverage": "possibly_truncated"},
                       {"schema_version": 1}, {"page_limit": 9}, {"repo_id": 18},
                       {"query": {**original["query"], "per_page": 50}},
                       {"query": {**original["query"], "sha": "a" * 40}},
                       {"snapshot_sha256": "0" * 64}, {"retained_missing_author_date": 0}):
            meta.write_text(json.dumps({**original, **change}))
            with self.subTest(change=change), self.assertRaises(ValueError):
                verify_window(path, tip, BOUNDS[0], BOUNDS[1])
        meta.write_text(json.dumps(original))
        with self.assertRaisesRegex(ValueError, "start_utc"):
            verify_window(path, tip, BOUNDS[1], BOUNDS[2])

    def test_reject_invalid_tip_evidence(self):
        path = self.folder / "tip.json"
        original = json.loads(path.read_bytes())
        for change in ({"fork": True}, {"private": True}, {"advertisement": []},
                       {"sha": "0" * 40}, {"canonical": "another/repo"}):
            path.write_text(json.dumps({**original, **change}))
            with self.subTest(change=change), self.assertRaises(ValueError):
                read_tip(self.folder, self.repo)

    def test_overlap_refused_even_with_a_matching_checksum(self):
        path = self.folder / "w2.jsonl"
        rows = [json.loads(line) for line in path.read_bytes().splitlines()]
        rows[0]["sha"] = json.loads((self.folder / "w1.jsonl").read_bytes().splitlines()[0])["sha"]
        content = "".join(json.dumps(row) + "\n" for row in rows).encode()
        path.write_bytes(content)
        meta = path.with_suffix(".manifest.json")
        original = json.loads(meta.read_bytes())
        meta.write_text(json.dumps({**original, "snapshot_sha256": sha256(content).hexdigest()}))
        with self.assertRaisesRegex(ValueError, "overlap"):
            summarize_case(self.root, self.root / "check", self.repo)
