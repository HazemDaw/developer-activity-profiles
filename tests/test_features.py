import unittest
from nir_devprofiles.features import build_developer_features


class FeatureTests(unittest.TestCase):
    def test_aggregates_deduplicated_commits_and_active_days(self):
        records = [
            {"repo": "team/repo", "sha": "abc", "author_login": "alice", "author_type": "User", "authored_at": "2026-01-01T10:00:00Z", "is_merge": False},
            {"repo": "team/repo", "sha": "abc", "author_login": "alice", "author_type": "User", "authored_at": "2026-01-01T10:00:00Z", "is_merge": False},
            {"repo": "team/repo", "sha": "def", "author_login": "alice", "author_type": "User", "authored_at": "2026-01-02T11:00:00+01:00", "is_merge": True},
            {"repo": "team/repo", "sha": "ghi", "author_login": "helper[bot]", "author_type": "Bot", "authored_at": "2026-01-01T10:00:00Z", "is_merge": False},
            {"repo": "team/repo", "sha": "jkl", "author_login": None, "author_type": None, "authored_at": "2026-01-01T10:00:00Z", "is_merge": False},
        ]
        rows, audit = build_developer_features(records)
        self.assertEqual(rows, [{"repo": "team/repo", "author_login": "alice", "observed_commit_count": 2, "observed_active_days": 2, "observed_merge_commit_count": 1}])
        self.assertEqual(audit["excluded_bot"], 1)
        self.assertEqual(audit["excluded_unknown_account"], 1)
        self.assertTrue(all("expertise" not in key for key in rows[0]))

    def test_bad_dates_are_reported(self):
        rows, audit = build_developer_features([{"repo":"a/b","sha":"1","author_login":"a","authored_at":None}])
        self.assertEqual(rows, [])
        self.assertEqual(audit["excluded_unparseable_date"], 1)


if __name__ == "__main__":
    unittest.main()
