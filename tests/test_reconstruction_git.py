"""Offline checks for the reconstruction Git boundary. No remote process is started."""
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import Mock, patch

from experiments.replication.config import Case
from experiments.replication.synthetic import Fixture, fake_metadata
from experiments.replication.transport import Client, Response
from scripts import reconstruct as rec, reconstruction_git as git


def result(code=0, out=b"", err=b""):
    return subprocess.CompletedProcess([], code, out, err)


class GitTransportTests(unittest.TestCase):
    def setUp(self):
        # Offline command tests must not require the collection machine's exact CA store.
        folder = self.enterContext(tempfile.TemporaryDirectory())
        root = Path(folder).resolve()
        (root / "cmd").mkdir()
        (root / "cmd/git.exe").touch()
        self.ca = root / "mingw64/etc/ssl/certs/ca-bundle.crt"
        self.enterContext(patch.object(git, "GIT_CA", self.ca))
        self.trust = self.enterContext(patch.object(git, "verified_context"))

    def test_isolated_git_commands_and_cleanup(self):
        noise = {key: "fixture-private" for key in
                 ("GITHUB_TOKEN", "GH_TOKEN", "GIT_TRACE", "GIT_ASKPASS", "GIT_SSL_NO_VERIFY",
                  "GIT_CONFIG_COUNT", "GIT_SSL_CAINFO", "CURL_CA_BUNDLE", "HTTPS_PROXY",
                  "SSH_AUTH_SOCK", "SSL_CERT_FILE", "GIT_DIR", "GIT_EXEC_PATH")}
        outputs = [result(), result(), result(out=b"false\n"), result(out=b"1 a\n")]
        with patch.dict(os.environ, noise), patch.object(git.subprocess, "run", side_effect=outputs) as run:
            self.assertEqual(git.fetch_history(git.FIXTURE, git.PIN), ["1 a"])
        calls = run.call_args_list
        self.assertEqual(len(calls), 4)
        folder = calls[0].kwargs["cwd"]
        self.assertFalse(Path(folder).exists())
        for call, op in zip(calls, ["init", "fetch", "rev-parse", "rev-list"], strict=True):
            cmd = call.args[0]
            self.assertTrue(Path(cmd[0]).is_absolute())
            for value in (op, "--no-replace-objects", "http.sslVerify=true",
                          "http.followRedirects=false", "credential.helper="):
                self.assertIn(value, cmd)
            self.assertEqual(call.kwargs["cwd"], folder)
            self.assertTrue(call.kwargs["capture_output"])
            env = call.kwargs["env"]
            self.assertFalse(noise.keys() & env.keys())
            self.assertEqual(env["HOME"], folder)
            self.assertEqual(env["GIT_ALLOW_PROTOCOL"], "https")
            self.assertEqual(env["GIT_CONFIG_NOSYSTEM"], "1")
            self.assertEqual(env["GIT_CONFIG_GLOBAL"], os.devnull)
            self.assertEqual(env["GIT_NO_LAZY_FETCH"], "1")
            self.assertEqual(env["GIT_TERMINAL_PROMPT"], "0")
        self.assertIn("--bare", calls[0].args[0])
        self.assertEqual(calls[1].args[0][-5:],
                         ["fetch", "--no-tags", "--filter=tree:0", git.FIXTURE.remote, git.PIN])
        self.assertEqual(calls[2].args[0][-1], "--is-shallow-repository")
        self.assertEqual(calls[3].args[0][-5:],
                         ["rev-list", "--topo-order", "--timestamp", "--parents", git.PIN])

    def test_windows_profile_checks_bundle_before_use_even_on_linux_ci(self):
        cmd = git.git_settings(True)
        self.trust.assert_called_once_with("git-windows")
        self.assertEqual(Path(cmd[0]).name, "git.exe")
        self.assertIn("http.sslBackend=openssl", cmd)
        self.assertIn(f"http.sslCAInfo={self.ca}", cmd)
        self.trust.side_effect = git.TrustConfigurationError("private details")
        with self.assertRaises(git.HistoryError) as error:
            git.git_settings(True)
        self.assertEqual(error.exception.report["category"], "trust")
        self.assertNotIn("private details", str(error.exception))

    def test_bad_pin_or_remote_fails_without_process(self):
        with patch.object(git.subprocess, "run") as run:
            for case, sha in ((git.FIXTURE, "HEAD"), (Case("../unsafe", 1, ""), git.PIN),
                              (Case("user@host/unsafe", 1, ""), git.PIN)):
                with self.assertRaises(git.HistoryError):
                    git.fetch_history(case, sha)
            run.assert_not_called()

    def test_command_failures_stop_without_retry_or_leak(self):
        noise = b"Authorization: Bearer private-marker https://user:private-marker@example.invalid"
        for index, op in enumerate(("init", "fetch", "shallow_check", "rev_list")):
            outputs = [result(), result(), result(out=b"false\n")][:index] + [result(128, err=noise)]
            with self.subTest(op=op), patch.object(git.subprocess, "run", side_effect=outputs) as run:
                with self.assertRaises(git.HistoryError) as error:
                    git.fetch_history(git.FIXTURE, git.PIN)
                self.assertEqual(run.call_count, index + 1)
                self.assertFalse(Path(run.call_args.kwargs["cwd"]).exists())
                self.assertEqual(error.exception.report, {
                    "operation": op, "category": "unknown", "exit_code": 128,
                    "diagnostic": "Unclassified failure"})

    def test_classification_is_closed(self):
        for message, category in ((b"schannel: AcquireCredentialsHandle failed: SEC_E_NO_CREDENTIALS",
                                   "schannel"), (b"SSL certificate problem", "certificate"),
                                  (b"error setting certificate file", "trust"),
                                  (b"permission denied", "permission"), (b"not our ref", "pin"),
                                  (b"could not resolve host", "dns"), (b"connection reset", "network"),
                                  (b"unsupported SSL backend", "tls"), (b"\xff", "unknown")):
            self.assertEqual(git.classify(message + b" private-marker"), category)
        self.assertNotIn("private-marker", str(git.HistoryError("private-marker", "private-marker")))

    def test_timeout_and_process_creation_errors_do_not_echo_details(self):
        for exc, category in ((subprocess.TimeoutExpired("private-marker", 900), "timeout"),
                              (PermissionError("private-marker"), "permission"),
                              (FileNotFoundError("private-marker"), "executable")):
            with patch.object(git.subprocess, "run", side_effect=exc), self.assertRaises(git.HistoryError) as e:
                git.run_git("fetch", [], ".")
            self.assertEqual(e.exception.report["category"], category)
            self.assertIsNone(e.exception.report["exit_code"])
            self.assertNotIn("private-marker", str(e.exception))

    def test_shallow_or_filter_failure_blocks_walk(self):
        for outputs, category in (([result(), result(err=b"warning: filtering not recognized by server")],
                                   "filter"), ([result(), result(), result(out=b"true\n")], "shallow"),
                                  ([result(), result(), result(out=b"")], "shallow")):
            with patch.object(git.subprocess, "run", side_effect=outputs) as run:
                with self.assertRaises(git.HistoryError) as e:
                    git.fetch_history(git.FIXTURE, git.PIN)
                self.assertEqual(e.exception.report["category"], category)
                self.assertEqual(run.call_count, len(outputs))

    def test_directory_errors_and_secondary_cleanup_failure(self):
        with patch.object(git.tempfile, "TemporaryDirectory", side_effect=PermissionError), \
                self.assertRaises(git.HistoryError) as e:
            git.fetch_history(git.FIXTURE, git.PIN)
        self.assertEqual(e.exception.report["operation"], "prepare")
        tmp = Mock(name="temporary")
        tmp.name = "synthetic"
        tmp.cleanup.side_effect = OSError("private-marker")
        for fail in (True, False):
            answers = [result(128)] if fail else [result(), result(), result(out=b"false"), result()]
            with patch.object(git.tempfile, "TemporaryDirectory", return_value=tmp), \
                    patch.object(git.subprocess, "run", side_effect=answers), \
                    self.assertRaises(git.HistoryError) as e:
                git.fetch_history(git.FIXTURE, git.PIN)
            self.assertEqual(e.exception.report["operation"], "init" if fail else "cleanup")
            self.assertEqual(e.exception.report.get("cleanup_failed", False), fail)

    def test_fixture_refuses_changed_graph_and_no_network_by_default(self):
        with patch.object(git, "fetch_history") as fetch, patch("sys.argv", ["fixture"]), \
                redirect_stderr(StringIO()), self.assertRaises(SystemExit):
            git.main()
        fetch.assert_not_called()
        with patch.object(git, "fetch_history", return_value=["1 " + git.PIN]) as fetch, \
                self.assertRaises(git.HistoryError):
            git.verify_fixture()
        fetch.assert_called_once_with(git.FIXTURE, git.PIN)
        with self.assertRaisesRegex(git.HistoryError, "graph"):
            git.check_graph(["1 " + git.PIN + " " + "1" * 40], git.PIN, {})

    def test_fixture_error_output_contains_only_fixed_fields(self):
        stream = StringIO()
        with patch("sys.argv", ["fixture", "--check-fixture"]), redirect_stdout(stream), \
                patch.object(git, "fetch_history", side_effect=git.HistoryError("fetch", "trust", 128)), \
                self.assertRaises(SystemExit):
            git.main()
        self.assertEqual(json.loads(stream.getvalue()), git.HistoryError("fetch", "trust", 128).report)

    def test_local_checks_restore_credential_even_on_failure(self):
        with patch.dict(os.environ, GITHUB_TOKEN="fixture"):
            with self.assertRaises(RuntimeError), rec.without_api_token():
                self.assertNotIn("GITHUB_TOKEN", os.environ)
                raise RuntimeError
            self.assertEqual(os.environ["GITHUB_TOKEN"], "fixture")

    def test_campaign_records_only_sanitized_git_diagnostics(self):
        fx = Fixture()
        case, _, cap = rec.plan()[0]

        def send(url):
            return Response(200, {}, fake_metadata(case) if url == case.endpoint else fx.page(url))

        msg = b"schannel: AcquireCredentialsHandle failed: (0x8009030E) private-marker"
        with tempfile.TemporaryDirectory() as tmp, patch.object(rec, "plan", return_value=[(case, fx.pin, cap)]), \
                patch.object(git.subprocess, "run", side_effect=[result(), result(128, err=msg)]) as run:
            path = Path(tmp) / "attempt"
            with self.assertRaises(git.HistoryError):
                rec.campaign(Client(send), rec.fetch_history, {"code_revision": "fixture"}, path)
            audit = rec.read(path / "failure.json")
            self.assertEqual(audit["git"], git.HistoryError("fetch", "schannel", 128).report)
            self.assertEqual(audit["requests"], 4)
            self.assertEqual(run.call_count, 2)
            self.assertNotIn("private-marker", str(audit))
            self.assertFalse((path / "receipt.json").exists())
