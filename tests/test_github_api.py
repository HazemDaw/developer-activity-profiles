import json
import unittest
from unittest.mock import Mock, patch
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit

from nir_devprofiles.github_api import API_VERSION, GitHubAPIError, collect_commit_records, fetch_json, iso_utc

PIN = "f" * 40
START = "2026-01-01T00:00:00Z"
END = "2026-01-02T00:00:00Z"
REPO = {"id": 42, "default_branch": "main", "private": False}
ENDPOINT = "https://api.github.com/repos/team/project"


def item(n, date=START, *, account=7, login="example", kind="User", parents=1):
    return {
        "sha": f"{n:040x}", "author": {"id": account, "login": login, "type": kind},
        "committer": {"id": 999}, "parents": [{} for _ in range(parents)],
        "commit": {"author": {"date": "2025-12-20T12:00:00Z", "name": "private-name"},
                   "committer": {"date": date, "email": "private-email"}, "message": "private-message"},
    }


def collect(*pages, **overrides):
    fetch = Mock(side_effect=[REPO, *pages])
    records, manifest = collect_commit_records("team/project", START, END, pinned_sha=PIN,
                                               fetch=fetch, **overrides)
    return records, manifest, fetch


class ApiTests(unittest.TestCase):
    def test_identity_and_all_pages_pinned_with_padded_bounds(self):
        rows, m, fetch = collect([item(1), item(2)], [item(3)], per_page=2)
        self.assertEqual(fetch.call_args_list[0].args, (ENDPOINT,))
        for page, call in enumerate(fetch.call_args_list[1:], 1):
            url = urlsplit(call.args[0])
            self.assertEqual(url.path, "/repos/team/project/commits")
            self.assertEqual(parse_qs(url.query), {
                "sha": [PIN], "since": ["2025-12-31T23:59:59Z"], "until": ["2026-01-02T00:00:01Z"],
                "per_page": ["2"], "page": [str(page)],
            })
        self.assertEqual([r["sha"] for r in rows], [f"{n:040x}" for n in (1, 2, 3)])
        self.assertEqual((m["repo_id"], m["default_branch_at_retrieval"], m["api_version"]), (42, "main", API_VERSION))
        self.assertEqual((m["pages_fetched"], m["coverage"]), (2, "complete"))
        self.assertEqual(m["query"]["sha"], PIN)
        self.assertEqual((m["start_utc"], m["end_utc"]), (START, END))

    def test_eligibility_follows_committer_clock_in_utc(self):
        inside = item(1, "2025-12-31T22:00:00-02:00", parents=2)
        at_end = item(2, "2026-01-02T03:00:00+03:00")
        at_end["commit"]["author"]["date"] = START
        rows, m, _ = collect([inside, at_end, item(3, "2025-12-31T23:59:59.999999Z"),
                              item(4, "2026-01-01T23:59:59.999999Z")])
        self.assertEqual(m["counts"]["out_of_window"], 2)
        self.assertEqual([r["sha"] for r in rows], [inside["sha"], f"{4:040x}"])
        self.assertEqual(rows[0], {
            "repo_id": 42, "sha": inside["sha"], "author_id": 7, "author_type": "User",
            "authored_at": "2025-12-20T12:00:00Z", "committed_at": START, "parent_count": 2,
        })
        for sensitive in ("private-name", "private-email", "private-message", "example"):
            self.assertNotIn(sensitive, json.dumps([rows, m]))

    def test_exclusion_order_and_audit_reconcile_across_pages(self):
        bad_date = item(2, None, account=None)
        unlinked = item(4)
        unlinked["author"] = None
        rows, m, _ = collect(
            [{}, bad_date, item(3, END, account=None), unlinked, item(5, account=True)],
            [item(2), item(6, kind="Bot"), item(7, login="ci[bot]"), item(8, kind=None)],
            per_page=5,
        )
        self.assertEqual(m["counts"], {"missing_sha": 1, "duplicate": 1, "invalid_date": 1,
                                       "out_of_window": 1, "unlinked_author": 2, "bot": 2,
                                       "invalid_record": 0, "retained": 1})
        self.assertEqual(sum(m["counts"].values()), m["received"])
        self.assertEqual(len(rows), 1)
        self.assertEqual(m["retained_unknown_type"], 1)

    def test_bad_committer_dates_and_missing_author_dates(self):
        partial = item(1, parents=0)
        partial["commit"]["author"] = None
        rows, m, _ = collect([partial, item(2, "invalid"), item(3, "2026-01-01T12:00:00")])
        self.assertIsNone(rows[0]["authored_at"])
        self.assertEqual(rows[0]["parent_count"], 0)
        self.assertEqual(m["counts"]["invalid_date"], 2)
        self.assertEqual(m["retained_missing_author_date"], 1)

    def test_full_final_page_vs_confirmed_empty_page(self):
        for pages, status in (([[item(1)]], "possibly_truncated"), ([[item(1)], []], "complete"),
                              ([[]], "complete")):
            with self.subTest(status=status, pages=len(pages)):
                _, m, fetch = collect(*pages, per_page=1, max_pages=len(pages))
                self.assertEqual(m["coverage"], status)
                self.assertEqual(fetch.call_count, 1 + len(pages))
                self.assertEqual(sum(m["counts"].values()), m["received"])

    def test_page_failure_preserves_partial_coverage(self):
        rows, m, _ = collect([item(1)], GitHubAPIError("GitHub returned HTTP 403"), per_page=1)
        self.assertEqual((len(rows), m["coverage"], m["pages_fetched"], m["received"]), (1, "failed", 1, 1))
        self.assertIn("403", m["error"])

    def test_malformed_pages_and_parent_counts_fail_closed(self):
        bad = item(1)
        del bad["parents"]
        for page in ({"error": "private-message"}, [bad], ["not a record"]):
            with self.subTest(page=type(page)):
                _, m, _ = collect(page)
                self.assertEqual(m["coverage"], "failed")
                self.assertEqual(sum(m["counts"].values()), m["received"])
                self.assertNotIn("private-message", json.dumps(m))

    def test_repo_id_required_and_private_repos_excluded(self):
        for metadata in ({}, {**REPO, "id": False}, {**REPO, "private": True}):
            fetch = Mock(return_value=metadata)
            rows, m = collect_commit_records("a/b", START, END, pinned_sha=PIN, fetch=fetch)
            self.assertEqual((rows, m["coverage"], m["pages_fetched"]), ([], "failed", 0))
            fetch.assert_called_once()

    def test_invalid_parameters_fail_before_request(self):
        defaults = dict(repo="team/project", since=START, until=END, pinned_sha=PIN)
        for override in ({"repo": "https://github.com/a/b"}, {"repo": "../b"}, {"since": END},
                         {"until": "2026-01-02"}, {"pinned_sha": "main"}, {"pinned_sha": "abcd"},
                         {"max_pages": 0}, {"per_page": 101}):
            with self.subTest(override=override):
                fetch = Mock()
                with self.assertRaises(ValueError):
                    collect_commit_records(**{**defaults, **override}, fetch=fetch)
                fetch.assert_not_called()

    def test_timezone_is_mandatory_and_fraction_preserved(self):
        with self.assertRaises(ValueError):
            iso_utc("2026-01-01T00:00:00")
        self.assertEqual(iso_utc("2026-01-01T01:00:00.123456+01:00"), "2026-01-01T00:00:00.123456Z")

    @patch("nir_devprofiles.github_api.urlopen")
    def test_http_errors_do_not_disclose_body_headers_or_token(self, opener):
        opener.side_effect = HTTPError(ENDPOINT, 429, "secret-value", {}, None)
        with patch.dict("os.environ", {"GITHUB_TOKEN": "private-credential"}):
            with self.assertRaisesRegex(GitHubAPIError, r"^GitHub returned HTTP 429$"):
                fetch_json(ENDPOINT)
        request = opener.call_args.args[0]
        self.assertEqual(request.get_header("X-github-api-version"), API_VERSION)
        self.assertNotIn("Authorization", request.headers)
