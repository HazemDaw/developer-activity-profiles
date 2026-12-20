"""E1.0 REST and retry regression tests using only synthetic transports."""
from contextlib import redirect_stderr
import io
from pathlib import Path
import ssl
import tempfile
import unittest
from unittest.mock import Mock, patch
from urllib.parse import parse_qs, urlsplit

from experiments.replication.__main__ import main
from experiments.replication.acquire import attempts, capture_case
from experiments.replication.config import CASES, CASE_LIMIT, REQUEST_LIMIT, read
from experiments.replication.synthetic import Synthetic, fake_metadata, item
from experiments.replication.transport import Client, Response, github_get
from experiments.replication.verify import validate_case
from nir_devprofiles.github_api import GitHubAPIError


CASE = CASES[0]
PIN = "a" * 40


class Clock:
    def __init__(self):
        self.now = 100
        self.waits = []

    def sleep(self, seconds):
        self.waits.append(seconds)
        self.now += seconds

    def client(self, send):
        return Client(send, lambda: self.now, self.sleep)


def page(start, n):
    return [item(i + 1, 1, "2026-06-02T00:00:00Z", []) for i in range(start, start + n)]


class AcquisitionTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.clock = Clock()
        self.ok = Response(200, {}, fake_metadata(CASE))
        guard = patch("socket.create_connection", side_effect=AssertionError("network"))
        guard.start()
        self.addCleanup(guard.stop)

    def test_budget_and_short_page_boundaries(self):
        self.assertEqual((CASE_LIMIT, REQUEST_LIMIT), (406, 1624))
        for total, pages in ((0, 1), (100, 2), (9900, 100), (9999, 100), (10000, 100)):
            with self.subTest(total=total):
                folder = self.folder / str(total)
                folder.mkdir()

                def send(url):
                    if url == CASE.endpoint:
                        return self.ok
                    q = parse_qs(urlsplit(url).query)
                    self.assertEqual(q["per_page"], ["100"])
                    self.assertEqual(q["sha"], [PIN])
                    self.assertEqual(q["since"], ["2026-05-31T23:59:59Z"])
                    self.assertEqual(q["until"], ["2026-07-27T00:00:01Z"])
                    first = (int(q["page"][0]) - 1) * 100
                    return Response(200, {}, page(first, min(100, total - first)))

                client = self.clock.client(send)
                n, records = attempts(CASE, client, folder, "w1", PIN)
                m = read(folder / "w1-1/manifest.json")
                self.assertEqual(n, 1)
                self.assertEqual((m["pages_fetched"], m["page_limit"]), (pages, 100))
                self.assertEqual(client.total, pages + 1)
                if total < 10000:
                    self.assertEqual(m["coverage"], "complete")
                    self.assertEqual(len(records), total)
                else:
                    self.assertIsNone(records)
                    self.assertEqual(m["coverage"], "possibly_truncated")

    def test_capture_requires_the_explicit_collection_switch(self):
        with patch("experiments.replication.__main__.capture") as capture:
            for args in ([], ["--c"]):
                with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                    main(["capture", "fixture", *args])
            capture.assert_not_called()

    def test_failed_page_restarts_from_one_at_same_pin_without_combining(self):
        send = Mock(side_effect=[self.ok, Response(200, {}, page(0, 100)), Response(502, {}),
                                 self.ok, Response(200, {}, page(100, 1))])
        client = self.clock.client(send)
        n, records = attempts(CASE, client, self.folder, "w1", PIN)
        self.assertEqual((n, client.total, self.clock.waits), (2, 5, [60]))
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["sha"], f"{101:040x}")
        self.assertEqual(send.call_args_list[1], send.call_args_list[4])
        first = read(self.folder / "w1-1/manifest.json")
        self.assertEqual((first["coverage"], first["received"]), ("failed", 100))
        self.assertEqual(len(read(self.folder / "w1-1/attempt.json")["events"]), 3)
        self.assertEqual(read(self.folder / "w1-2/manifest.json")["before_exclusions"]["count"], 1)

    def test_later_of_reset_retry_after_and_minimum(self):
        for i, (response, delay) in enumerate((
            (Response(429, {"Retry-After": "75"}), 75),
            (Response(403, {"Retry-After": "80", "X-RateLimit-Reset": "300",
                            "X-RateLimit-Remaining": "0"}), 201),
            (Response(403, {}, limited=True), 60),
            (Response(429, {"Retry-After": "Thu, 01 Jan 1970 00:04:00 GMT"}), 140),
            (TimeoutError("secret"), 60),
            (ConnectionResetError(), 60),
        )):
            with self.subTest(i=i):
                folder = self.folder / str(i)
                folder.mkdir()
                clock = Clock()
                send = Mock(side_effect=[response, self.ok])
                n, result = attempts(CASE, clock.client(send), folder, "eligibility")
                self.assertEqual((n, clock.waits), (2, [delay]))
                self.assertIsNotNone(result)
                self.assertNotIn("secret", (folder / "eligibility-1/attempt.json").read_text())

    def test_preemptive_pause_and_hard_request_ceiling(self):
        send = Mock(side_effect=[Response(200, {"X-RateLimit-Remaining": "1",
                                               "X-RateLimit-Reset": "200"}), self.ok])
        client = self.clock.client(send)
        client.request(CASE.endpoint, [], 1)
        client.request(CASE.endpoint, [], 1)
        self.assertEqual(self.clock.waits, [101])
        client.total = REQUEST_LIMIT
        with self.assertRaises(GitHubAPIError):
            client.request(CASE.endpoint, [], 1)
        self.assertEqual(send.call_count, 2)

    def test_exhausted_retry_budget_keeps_both_failures(self):
        client = self.clock.client(Mock(side_effect=[Response(500, {}), Response(503, {})]))
        self.assertEqual(attempts(CASE, client, self.folder, "eligibility"), (2, None))
        for i in (1, 2):
            self.assertEqual(read(self.folder / f"eligibility-{i}/attempt.json")["exit_code"], 1)
        self.assertEqual(client.total, 2)

    def test_permission_tls_malformed_and_ambiguous_failures_are_terminal(self):
        for i, result in enumerate((
            Response(301, {}), Response(401, {}), Response(403, {}), Response(410, {}),
            Response(429, {"X-RateLimit-Remaining": "0"}), Response(429, {"Retry-After": "?"}),
            ssl.SSLCertVerificationError(), ValueError("private"), Response(200, {}, []),
            Response(200, {}, dict(self.ok.payload, id=1)), Response(200, {}, dict(self.ok.payload, fork=True)),
            Response(200, {}, dict(self.ok.payload, default_branch="changed")),
        )):
            with self.subTest(i=i):
                folder = self.folder / str(i)
                folder.mkdir()
                client = self.clock.client(Mock(side_effect=[result]))
                self.assertEqual(attempts(CASE, client, folder, "eligibility"), (1, None))
                self.assertEqual(client.total, 1)
        self.assertEqual(self.clock.waits, [])

    def test_invalid_records_and_response_structure_never_retry(self):
        for i, payload in enumerate(([None], [{"sha": "short"}], page(0, 101), {"secret": 1})):
            folder = self.folder / str(i)
            folder.mkdir()
            client = self.clock.client(Mock(side_effect=[self.ok, Response(200, {}, payload)]))
            self.assertEqual(attempts(CASE, client, folder, "w1", PIN), (1, None))
            self.assertEqual(read(folder / "w1-1/manifest.json")["coverage"], "failed")

    def test_retained_and_unlinked_bot_digest_excludes_invalid_and_duplicate(self):
        rows = page(0, 4)
        rows[1]["author"] = None
        rows[2]["author"]["login"] = "Example[BOT]"
        rows[3]["commit"]["committer"]["date"] = "2026-07-27T00:00:00Z"
        rows += [dict(rows[0], sha=rows[0]["sha"].upper()), {}, {"sha": "e" * 40}]
        client = self.clock.client(Mock(side_effect=[self.ok, Response(200, {}, rows)]))
        n, result = attempts(CASE, client, self.folder, "w1", PIN)
        audit = read(self.folder / "w1-1/manifest.json")
        self.assertEqual((n, len(result), audit["before_exclusions"]["count"]), (1, 1, 3))
        self.assertEqual(audit["counts"], dict(missing_sha=1, duplicate=1, invalid_date=1,
                                                out_of_window=1, unlinked_author=1, bot=1,
                                                retained=1, invalid_record=0))

    def test_failed_w2_preserves_w1_and_both_receipts(self):
        fixture = Synthetic()

        def send(url):
            if "since=2026-07" in url:
                return Response(503, {})
            return fixture.send(url)

        folder = self.folder / "case"
        digest = capture_case(CASE, self.clock.client(send), folder, fixture.observe, fixture.history)
        windows, audit, reasons = validate_case(folder, CASE, digest)
        self.assertEqual(set(windows), {"w1"})
        self.assertFalse(audit["w2"]["verified"])
        self.assertTrue(reasons)
        self.assertEqual(read(folder / "status.json")["requests"], 7)

    def test_transport_never_redirects_or_exposes_error_body(self):
        with patch("http.client.HTTPSConnection") as constructor:
            conn = constructor.return_value
            response = conn.getresponse.return_value
            response.status = 302
            response.getheader.return_value = None
            self.assertIsNone(github_get(CASE.endpoint).payload)
            conn.request.assert_called_once()
            self.assertTrue(constructor.call_args.kwargs["context"].check_hostname)
            conn.close.assert_called_once()
            with self.assertRaises(ValueError):
                github_get("https://example.invalid/")

    def test_confirmed_403_retry_uses_headers_without_reading_private_body(self):
        with patch("http.client.HTTPSConnection") as constructor:
            response = constructor.return_value.getresponse.return_value
            response.status = 403
            response.getheader.side_effect = {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "300"}.get
            client = self.clock.client(github_get)
            self.assertEqual(attempts(CASE, client, self.folder, "eligibility"), (2, None))
            self.assertEqual(self.clock.waits, [201])
            response.read.assert_not_called()

    def test_git_only_excluded_row_loss_prevents_temporal_evaluation(self):
        fixture = Synthetic()
        # A missing bot leaves the retained rows untouched but breaks the pre-exclusion set.
        fixture.fixtures[CASE].rows["w2"].pop(-2)
        folder = self.folder / "case"
        digest = capture_case(CASE, self.clock.client(fixture.send), folder,
                              fixture.observe, fixture.history)
        windows, audit, reasons = validate_case(folder, CASE, digest)
        self.assertEqual(set(windows), {"w1"})
        self.assertFalse(audit["w2"]["verified"])
        self.assertIn("SHA sets disagree", reasons[0])
        self.assertEqual(read(folder / "status.json")["exit_code"], 1)

    def test_eligibility_failure_does_not_observe_head(self):
        observe, history = Mock(), Mock()
        folder = self.folder / "case"
        digest = capture_case(CASE, self.clock.client(Mock(return_value=Response(401, {}))),
                              folder, observe, history)
        windows, _, reasons = validate_case(folder, CASE, digest)
        self.assertFalse(windows)
        self.assertTrue(reasons)
        observe.assert_not_called()
        history.assert_not_called()
