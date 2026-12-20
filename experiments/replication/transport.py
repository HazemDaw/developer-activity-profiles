"""Serial, accounted GitHub REST access. The caller retries entire attempts only."""
from dataclasses import dataclass
import errno
from email.utils import parsedate_to_datetime
from functools import partial
from hashlib import sha256
import http.client
import json
import os
from pathlib import Path
import socket
import ssl
import time
from urllib.parse import urlsplit

from nir_devprofiles.github_api import API_VERSION, GitHubAPIError
from .config import REQUEST_LIMIT


GIT_CA = Path(r"C:\Program Files\Git\mingw64\etc\ssl\certs\ca-bundle.crt")
GIT_CA_SHA256 = "3e68a959493625de324485c7e0314e68688af96b6efdfd80fb7f99e804493459"


class TrustConfigurationError(Exception):
    """Local configuration failure, never a transient network error."""


def verified_context(profile):
    """Select exactly one trust source before connecting. Never retry with another."""
    if os.environ.get("SSLKEYLOGFILE"):
        raise TrustConfigurationError("TLS key logging must be unset")
    if profile == "system":
        return ssl.create_default_context()
    if profile != "git-windows" or os.name != "nt":
        raise TrustConfigurationError("Unsupported TLS profile")
    try:
        pem = GIT_CA.read_bytes()
        if sha256(pem).hexdigest() != GIT_CA_SHA256:
            raise TrustConfigurationError("Unexpected Git CA bundle digest")
        # Load the bytes just checked, without merging the Windows CA and ROOT stores.
        # One descriptive label outside the ASCII PEM blocks contains Unicode.
        context = ssl.create_default_context(cadata=pem.decode("ascii", "backslashreplace"))
        if context.cert_store_stats()["x509_ca"] != 150:
            raise TrustConfigurationError("Incomplete Git CA bundle")
        return context
    except (OSError, UnicodeError, ValueError):
        raise TrustConfigurationError("Git CA bundle unavailable or invalid") from None


def tls_details(exc):
    """Keep only standard types, known OpenSSL symbols and bounded verification codes."""
    known = (ssl.SSLCertVerificationError, ssl.SSLEOFError, ssl.SSLZeroReturnError,
             ssl.SSLWantReadError, ssl.SSLWantWriteError)
    name = next((cls.__name__ for cls in known if isinstance(exc, cls)), "SSLError")
    details = {"type": name}
    reason = getattr(exc, "reason", None)
    # CPython exposes its OpenSSL symbol table. Fail closed on other runtimes.
    symbols = getattr(getattr(ssl, "_ssl", None), "err_names_to_codes", ())
    if type(reason) is str and (reason == "CERTIFICATE_VERIFY_FAILED" or reason in symbols):
        details["reason"] = reason
    code = getattr(exc, "verify_code", None)
    if type(code) is int and 0 <= code <= 65535:
        details["verify_code"] = code
    return details


@dataclass
class Response:
    status: int
    headers: dict
    payload: object = None
    limited: bool = False


def github_get(url, *, profile="system"):
    """One verified HTTPS request. Never follow redirects or persist headers/body."""
    parts = urlsplit(url)
    if parts.scheme != "https" or parts.netloc != "api.github.com":
        raise ValueError("Unexpected origin")
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "itmo-nir-e1",
               "X-GitHub-Api-Version": API_VERSION}
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = "Bearer " + token
    conn = http.client.HTTPSConnection(parts.netloc, timeout=30, context=verified_context(profile))
    try:
        conn.request("GET", parts.path + ("?" + parts.query if parts.query else ""), headers=headers)
        response = conn.getresponse()
        safe = {name: response.getheader(name) for name in
                ("Retry-After", "X-RateLimit-Reset", "X-RateLimit-Remaining")}
        result = Response(response.status, safe)
        if response.status == 200:
            result.payload = json.load(response)
        elif response.status == 403 and not (safe["Retry-After"] or safe["X-RateLimit-Remaining"] == "0"):
            # Only consult a message when headers do not distinguish a throttle from denial.
            try:
                body = json.loads(response.read())
            except ValueError:
                body = None
            result.limited = isinstance(body, dict) and "rate limit" in str(body.get("message", "")).lower()
        return result
    finally:
        conn.close()


recovery_get = partial(github_get, profile="git-windows")


def number(value):
    if value is None:
        return None
    if not str(value).isascii() or not str(value).isdigit():
        raise ValueError("Invalid rate timing")
    return int(value)


def retry_time(value, now):
    if value is None:
        return now
    if str(value).isdigit():
        return now + number(value)
    dt = parsedate_to_datetime(value)
    if dt.tzinfo is None:
        raise ValueError("Invalid retry date")
    return dt.timestamp()


class Client:
    def __init__(self, send, clock=time.time, sleep=time.sleep):
        self.send, self.clock, self.sleep = send, clock, sleep
        self.total = 0
        self.not_before = 0
        self.blocked = False

    def request(self, url, events, limit):
        if self.blocked or self.total >= REQUEST_LIMIT or len(events) >= limit:
            raise GitHubAPIError("Request budget or rate safety stop")
        delay = self.not_before - self.clock()
        if delay > 0:
            try:
                self.sleep(delay)
            except (ValueError, OverflowError, OSError):
                self.blocked = True
                raise GitHubAPIError("Required wait unavailable") from None
            if self.clock() < self.not_before:
                raise GitHubAPIError("Required wait incomplete")

        self.total += 1
        event = {"request": self.total, "time": self.clock(), "retryable": False}
        events.append(event)

        def stop(reason, retryable=False):
            event.update(error=reason, retryable=retryable)
            if retryable:
                self.not_before = max(self.not_before, self.clock() + 60)
                event["not_before"] = self.not_before
            raise GitHubAPIError(reason) from None

        try:
            response = self.send(url)
        except TrustConfigurationError:
            stop("TLS trust configuration failure")
        except ssl.SSLError as exc:
            event["tls"] = tls_details(exc)
            if isinstance(exc, ssl.SSLEOFError):
                stop("Interrupted connection", True)
            stop("TLS failure")
        except (ConnectionError, TimeoutError, http.client.IncompleteRead):
            stop("Transient network interruption", True)
        except (ValueError, AttributeError, http.client.HTTPException):
            stop("Malformed response")
        except OSError as exc:
            if exc.errno in (socket.EAI_AGAIN, errno.ENETDOWN, errno.ENETUNREACH, errno.EHOSTUNREACH):
                stop("Transient network interruption", True)
            stop("Unclassified transport failure")

        status, headers = response.status, response.headers
        event["status"] = status
        now = self.clock()
        try:
            remaining = number(headers.get("X-RateLimit-Remaining"))
            reset = number(headers.get("X-RateLimit-Reset"))
            retry = retry_time(headers.get("Retry-After"), now)
            if remaining in (0, 1) and not reset:
                raise ValueError("Reset time missing")
        except (ValueError, TypeError, OverflowError, OSError):
            self.blocked = True
            stop("Unknown rate-limit timing")
        event.update(remaining=remaining, reset=reset)
        if remaining is not None and remaining <= 1 and reset:
            self.not_before = max(self.not_before, reset + 1)
        if headers.get("Retry-After") is not None:
            self.not_before = max(self.not_before, retry)
        if self.not_before > now:
            event["not_before"] = self.not_before

        if status == 200:
            return response.payload
        if status == 429 or (status == 403 and (
                remaining == 0 or response.limited or headers.get("Retry-After") is not None)):
            stop("Rate limited", True)
        if 500 <= status < 600:
            stop("Transient server failure", True)
        stop("Terminal HTTP failure")
