"""Exercise the proposed R1 ledger entirely in temporary synthetic archives."""
from contextlib import redirect_stderr
from hashlib import sha256
import io
from pathlib import Path
import ssl
import tempfile
import unittest
from unittest.mock import Mock, patch

from experiments.replication import recovery
from experiments.replication.__main__ import main
from experiments.replication.acquire import capture, capture_case
from experiments.replication.config import (
    CASES, CASE_LIMIT, FAILED_CAPTURE, RECOVERY_CAPTURE, REQUEST_LIMIT, encode, read, save, utc_now,
)
from experiments.replication.synthetic import Synthetic
from experiments.replication.transport import Client, Response
from experiments.replication.verify import checked_run, validate_case
from nir_devprofiles.github_api import GitHubAPIError


class RecoveryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        home = Path(temp.name).resolve()
        self.prior, self.dest = home / FAILED_CAPTURE, home / RECOVERY_CAPTURE
        self.source = dict(protocol="E1.0", reviewed_revision="fixture", protocol_sha256="fixture",
                           code_revision=recovery.ORIGINAL_REVISION, dependencies={}, dirty=False,
                           source_sha256={"synthetic.py": "fixture"})
        digest = sha256(encode(self.source["source_sha256"])).hexdigest()
        for guard in (patch("socket.create_connection", side_effect=AssertionError("network")),
                      patch("experiments.replication.config.ROOT", home),
                      patch.object(recovery, "ORIGINAL_SOURCES", digest)):
            guard.start()
            self.addCleanup(guard.stop)
        self.prior.mkdir()
        original = Client(Mock(side_effect=ssl.SSLError("synthetic")))
        run = dict(source=self.source, synthetic=False, start=utc_now(), cases={})
        for case in CASES:
            run["cases"][case.repo] = capture_case(case, original, self.prior / case.name, None, None)
        run.update(requests=original.total, end=utc_now(), exit_code=1)
        save(self.prior / "run.json", run)
        save(self.prior / "run.sha256", sha256(encode(run)).hexdigest().encode())
        self.ledger = recovery.prior_ledger(self.prior, self.source)

    def test_driver_requires_both_explicit_acknowledgements(self):
        with patch("experiments.replication.__main__.prepare") as prepare:
            for switch in ("--collection-authorized", "--recovery-authorized"):
                with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                    main(["capture", RECOVERY_CAPTURE, switch])
            prepare.assert_not_called()

    def test_changed_evidence_aborts_before_trust_check_or_output(self):
        with patch.object(recovery, "verified_context") as context:
            with self.assertRaises(ValueError):
                recovery.prepare(self.dest, dict(self.source, protocol_sha256="changed"))
            path = self.prior / CASES[0].name / "eligibility-1/attempt.json"
            path.write_bytes(path.read_bytes() + b" ")
            with self.assertRaises(ValueError):
                recovery.prepare(self.dest, self.source)
            context.assert_not_called()
        self.assertFalse(self.dest.exists())

    def test_fixed_destination_clean_source_and_local_authentication(self):
        with patch.dict("os.environ", {}, clear=True), patch.object(recovery, "verified_context") as context:
            for path, source in ((self.dest.with_name("another"), self.source),
                                 (self.dest, dict(self.source, dirty=True)), (self.dest, self.source)):
                with self.assertRaises(ValueError):
                    recovery.prepare(path, source)
            context.assert_not_called()
            with patch.dict("os.environ", GITHUB_TOKEN="fixture"):
                self.assertEqual(recovery.prepare(self.dest, self.source), self.ledger)
                context.assert_called_once_with("git-windows")
                self.dest.mkdir()
                with self.assertRaises(ValueError):
                    recovery.prepare(self.dest, self.source)

    def test_final_eligibility_consumes_one_request_even_on_transient_failure(self):
        now = [0]

        def advance(delay):
            now[0] += delay

        send = Mock(return_value=Response(503, {}))
        client = Client(send, lambda: now[0], advance)
        run = capture(self.dest, client, None, None, self.source, synthetic=False, recovery=self.ledger)
        self.assertEqual((send.call_count, run["requests"], client.total, run["exit_code"]), (4, 4, 8, 1))
        self.assertEqual(now[0], 180)
        for i, case in enumerate(CASES, 5):
            folder = self.dest / case.name
            self.assertEqual(read(folder / "status.json")["attempts"], {"eligibility": 1})
            self.assertEqual(read(folder / "eligibility-1/attempt.json")["events"][0]["request"], i)
        self.assertEqual(checked_run(self.dest, self.source, False), run)
        with self.assertRaises(FileExistsError):
            capture(self.dest, Client(send), None, None, self.source, synthetic=False, recovery=self.ledger)
        self.assertEqual(send.call_count, 4)

    def test_recovery_keeps_two_windows_and_detects_a_reset_request_number(self):
        fixture = Synthetic()
        run = capture(self.dest, Client(fixture.send), fixture.observe, fixture.history,
                      self.source, synthetic=False, recovery=self.ledger)
        self.assertEqual(checked_run(self.dest, self.source, False), run)
        for case in CASES:
            windows, _, reasons = validate_case(self.dest / case.name, case, run["cases"][case.repo])
            self.assertEqual((set(windows), reasons), ({"w1", "w2"}, []))
        receipt = self.dest / CASES[0].name / "eligibility-1/attempt.json"
        event = read(receipt)
        event["events"][0]["request"] = 1
        receipt.write_bytes(encode(event))
        with self.assertRaisesRegex(ValueError, "sequence"):
            checked_run(self.dest, self.source, False)

    def test_remaining_budget_and_no_ledger_reset(self):
        self.assertEqual((CASE_LIMIT - 1, REQUEST_LIMIT - self.ledger["prior_requests"]), (405, 1620))
        send = Mock(return_value=Response(200, {}))
        client = Client(send)
        with self.assertRaises(ValueError):
            capture(self.dest, client, None, None, self.source, synthetic=False)
        self.assertFalse(self.dest.exists())
        client.total = self.ledger["prior_requests"]
        for _ in range(1620):
            client.request("synthetic", [], 1)
        with self.assertRaises(GitHubAPIError):
            client.request("synthetic", [], 1)
        self.assertEqual(send.call_count, 1620)
