import unittest
from nir_devprofiles.github_api import collect_commit_records, iso_utc


class ApiTests(unittest.TestCase):
    def test_timezone_is_mandatory(self):
        with self.assertRaises(ValueError):
            iso_utc("2026-01-01T00:00:00")

    def test_since_before_until(self):
        with self.assertRaises(ValueError):
            collect_commit_records("owner/repo", "2026-02-01T00:00:00Z", "2026-01-01T00:00:00Z", fetch=lambda _: [])

    def test_one_page_and_minimal_fields(self):
        seen_urls = []
        def fake_fetch(url):
            seen_urls.append(url)
            return [{
                "sha": "abc", "author": {"login": "alice", "type": "User", "email": "do-not-collect@example.com"},
                "commit": {"author": {"date": "2026-01-02T10:00:00Z", "email": "do-not-collect@example.com"}},
                "parents": [{"sha":"p1"}],
            }]
        records, manifest = collect_commit_records(
            "team/repo", "2026-01-01T00:00:00Z", "2026-02-01T00:00:00Z", max_pages=2, fetch=fake_fetch
        )
        self.assertEqual(manifest["records"], 1)
        self.assertFalse(manifest["possibly_truncated"])
        self.assertEqual(len(seen_urls), 1)
        self.assertIn("since=2026-01-01T00%3A00%3A00Z", seen_urls[0])
        self.assertNotIn("email", str(records))
        self.assertEqual(records[0]["author_login"], "alice")

    def test_cap_marks_possible_truncation(self):
        item = lambda i: {"sha":str(i), "author":None, "commit":{"author":{"date":"2026-01-01T00:00:00Z"}},"parents":[]}
        records, manifest = collect_commit_records("a/b","2026-01-01T00:00:00Z","2026-01-02T00:00:00Z",max_pages=1,per_page=2,fetch=lambda url:[item(1),item(2)])
        self.assertEqual(len(records),2)
        self.assertTrue(manifest["possibly_truncated"])

    def test_bad_repo_rejected(self):
        with self.assertRaises(ValueError):
            collect_commit_records("https://github.com/a/b", "2026-01-01T00:00:00Z", "2026-02-01T00:00:00Z", fetch=lambda _: [])


if __name__ == "__main__":
    unittest.main()
