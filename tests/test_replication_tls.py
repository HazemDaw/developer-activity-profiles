"""Offline checks for the fixed diagnostic endpoint and sanitized TLS receipts."""
from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
import io
import json
import os
import ssl
import unittest
from unittest.mock import Mock, patch

from experiments.replication import tls_check, transport
from experiments.replication.transport import Client, Response, TrustConfigurationError, verified_context
from nir_devprofiles.github_api import GitHubAPIError


class TLSTests(unittest.TestCase):
    def setUp(self):
        for guard in (patch("socket.create_connection", side_effect=AssertionError("network")),
                      patch.dict(os.environ, {}, clear=True)):
            guard.start()
            self.addCleanup(guard.stop)

    def test_default_requires_peer_and_hostname_verification(self):
        context = verified_context("system")
        self.assertTrue(context.check_hostname)
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        with self.assertRaises(TrustConfigurationError):
            verified_context("typo")
        with patch.dict(os.environ, SSLKEYLOGFILE="secret"), self.assertRaises(TrustConfigurationError):
            verified_context("system")

    def test_profile_loads_only_checked_bytes_and_requires_all_anchors(self):
        pem = b"synthetic label \xc3\xa9\n"
        with patch.object(transport, "GIT_CA") as bundle, patch.object(transport, "os") as system, \
                patch.object(transport, "GIT_CA_SHA256", sha256(pem).hexdigest()), \
                patch("ssl.create_default_context") as context:
            system.name, system.environ = "nt", {}
            bundle.read_bytes.return_value = pem
            context.return_value.cert_store_stats.return_value = {"x509_ca": 150}
            self.assertIs(verified_context("git-windows"), context.return_value)
            context.assert_called_once_with(cadata=pem.decode("ascii", "backslashreplace"))
            bundle.read_bytes.assert_called_once()
            context.return_value.cert_store_stats.return_value = {"x509_ca": 149}
            with self.assertRaises(TrustConfigurationError):
                verified_context("git-windows")

    def test_bad_or_missing_bundle_is_terminal_before_connect_without_fallback(self):
        with patch.object(transport, "GIT_CA") as bundle, patch.object(transport, "os") as system, \
                patch("ssl.create_default_context") as context, patch("http.client.HTTPSConnection") as conn:
            system.name, system.environ = "nt", {}
            bundle.read_bytes.side_effect = [b"wrong", OSError("private path")]
            for _ in range(2):
                events = []
                with self.assertRaisesRegex(GitHubAPIError, "TLS trust configuration failure"):
                    Client(transport.recovery_get).request(tls_check.ENDPOINT, events, 1)
                self.assertFalse(events[0]["retryable"])
                self.assertNotIn("private", str(events))
            context.assert_not_called()
            conn.assert_not_called()

    def test_certificate_failure_keeps_code_and_symbol_only(self):
        error = ssl.SSLCertVerificationError("private URL")
        error.reason, error.verify_code, error.verify_message = "CERTIFICATE_VERIFY_FAILED", 2, "private"
        events = []
        with self.assertRaises(GitHubAPIError) as failure:
            Client(Mock(side_effect=error)).request(tls_check.ENDPOINT, events, 1)
        self.assertTrue(failure.exception.__suppress_context__)
        self.assertEqual(events[0]["tls"], {"type": "SSLCertVerificationError",
                                           "reason": "CERTIFICATE_VERIFY_FAILED", "verify_code": 2})
        self.assertFalse(events[0]["retryable"])
        self.assertNotIn("private", json.dumps(events))

    def test_unknown_tls_errors_are_terminal_and_eof_remains_a_known_interruption(self):
        class PrivateName(ssl.SSLError):
            reason = "PRIVATE_SYMBOL"
            verify_code = "private"

        for error, retry, name in [(PrivateName("private"), False, "SSLError"),
                                   (ssl.SSLEOFError("private"), True, "SSLEOFError")]:
            events = []
            with self.assertRaises(GitHubAPIError):
                Client(Mock(side_effect=error)).request(tls_check.ENDPOINT, events, 1)
            self.assertEqual(events[0]["retryable"], retry)
            self.assertEqual(events[0]["tls"], {"type": name})
            self.assertNotIn("private", str(events).lower())

    def test_nonstudy_command_uses_one_fixed_request_and_never_retries(self):
        core = {"resources": {"core": {"limit": 5000}}, "private": "private"}
        for result, status in (
            (Response(200, {"X-RateLimit-Remaining": "3000"}, core), 0),
            (Response(200, {}, core), 1),
            (Response(200, {}, {}), 1),
            (Response(200, {}, {"resources": {"core": {"limit": 60}}}), 1),
            (Response(503, {}), 1),
            (ssl.SSLEOFError("private"), 1),
        ):
            out = io.StringIO()
            with patch.object(tls_check, "recovery_get", side_effect=[result]) as get, redirect_stdout(out):
                self.assertEqual(tls_check.main(["--profile", "git-windows"]), status)
            get.assert_called_once_with("https://api.github.com/rate_limit")
            self.assertNotIn("private", out.getvalue())
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            tls_check.main(["--profile", "system", "https://example.invalid/"])
