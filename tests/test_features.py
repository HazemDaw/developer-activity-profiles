import unittest

from nir_devprofiles.features import build_developer_features, pair_windows


def record(n, author_id=7, repo_id=12, date="2026-01-01T00:00:00Z", parents=1):
    return {"repo_id": repo_id, "sha": f"{n:040x}", "author_id": author_id,
            "author_type": "User", "authored_at": None, "committed_at": date, "parent_count": parents}


class FeatureTests(unittest.TestCase):
    def test_deduplicates_by_repository_and_sha_before_grouping(self):
        rows, audit = build_developer_features([
            record(1), record(1, author_id=99, parents=2, date="2026-01-03T00:00:00Z"),
            record(2, date="2026-01-02T01:00:00+02:00", parents=2), record(1, repo_id=13),
            record(3, date="2026-01-02T02:00:00Z"),
        ])
        self.assertEqual(rows[0], {"repo_id": 12, "author_id": 7, "observed_commit_count": 3,
                                   "observed_active_days": 2, "observed_merge_commit_count": 1,
                                   "commits_per_observed_date": 1.5})
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[1]["observed_commit_count"], 1)
        self.assertEqual(audit, {"input_records": 5, "duplicate": 1, "unique_commits": 4, "contributors_output": 2})

    def test_pairing_uses_numeric_keys_across_renames_and_windows(self):
        first, _ = build_developer_features([dict(record(1), author_login="old"), record(2, author_id=8)])
        second, _ = build_developer_features([dict(record(3), author_login="new"), record(4, repo_id=13),
                                               dict(record(5, author_id=9), author_login="old")])
        self.assertEqual(pair_windows(first, second), [(first[0], second[0])])
        self.assertEqual(pair_windows(first, []), [])
        with self.assertRaisesRegex(ValueError, "one feature row"):
            pair_windows(first + first, second)

    def test_rejects_legacy_rows(self):
        with self.assertRaisesRegex(ValueError, "Recollect"):
            build_developer_features([{"repo": "a/b", "author_login": "old", "authored_at": None}])
