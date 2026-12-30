# Stage 6B.3a · TLS diagnostics

**20 December 2026 · Transport validation only** · [Original failure audit](../stage6b3/README.md) · [Proposed recovery amendment](../../docs/replication_recovery_r1.md) · [Research log](../../docs/research_log.md)

**Finding.** Python intermittently failed to build a verified issuer path to `api.github.com` with the Windows-loaded trust set. The controlled replacement trust source passed five consecutive authenticated checks in fresh Python processes. The four original receipts say only `TLS failure`, with no exception subclass, verification code or HTTP status. The new evidence cannot identify each historical failure.

## Scope and evidence

All live diagnostic HTTP requests targeted `https://api.github.com/rate_limit`. Other API-host probes stopped at DNS, TCP or a verified TLS handshake. GitHub operations on this research project were separate. No replication endpoint, tip or history was queried. No new empirical observations, fits or scores entered the recovery decision.

The original preflight called [`github_get`](../replication/transport.py) directly. Capture ran in a new interpreter and called the same function through `Client.request`. Both used Python `http.client.HTTPSConnection` with a fresh default SSL context, hostname and chain verification, API version `2022-11-28`, direct routing and a 30-second timeout. The client adds request accounting, rate safety and error classification. It does not negotiate TLS itself. A quota check succeeding in the parent process could therefore miss a problem in a fresh process.

| Diagnostic comparison | Observations on this host |
| --- | --- |
| Three paired repetitions of preflight and collector process | Parent 3/3 HTTP 200. Fresh collector processes 1/3 HTTP 200 and 2/3 `SSLCertVerificationError`, `CERTIFICATE_VERIFY_FAILED`, code 2. |
| Direct vs explicit Windows user proxy, six pairs in one process | Direct 6/6 HTTP 200. Proxy 2/6 HTTP 200 and four `SSLEOFError` interruptions. Successful connections showed the same leaf. The unmodified collector does not use this proxy. |
| Two trust sets in each of six fresh processes, alternating order | Windows-loaded default 3/6 HTTP 200 and three code 2 failures (unable to get issuer certificate). Explicit Git CA file 6/6 HTTP 200. Same resolved address, stable CA sets within each profile, TLS 1.3 on success. |
| Follow-up with eight fresh default contexts, TLS only | Four verified and four failed with code 2. Both outcomes occurred with either candidate listed first by Python. |
| **Final code, fresh processes, 16:49:32–16:49:38 UTC** | **5/5 consecutive HTTP 200** using `Client(recovery_get)` and the checked bundle bytes. Each passed authenticated quota and rate-header checks. Zero retries, redirects or trust fallbacks. |

These are separate diagnostic series. They do not estimate a failure probability for acquisition. No diagnostic call consumes a study eligibility or commit request. Live calls still use GitHub infrastructure and can affect shared rate limits.

## Environment and interpretation

- **Runtime.** Windows build 26300, Python 3.11.5, Python OpenSSL 3.0.9. The default context required a peer certificate and hostname verification with TLS 1.2 minimum. It held 82 X.509 certificates including 79 CAs. Python's Windows ROOT and CA enumerations returned 79 and 20 entries. Current-user and machine Root views each returned 79, with overlap. Store entries are not additive.
- **Network.** DNS returned a routable IPv4 address and TCP 443 was reachable. A manual Windows user proxy pointed at a reachable loopback service with no API bypass. No PAC URL was configured. WinHTTP reported direct access. No active Windows VPN profile or obvious tunnel adapter was detected among the active interfaces. These observations cannot rule out third-party filtering. No HTTP(S) proxy environment override, `SSL_CERT_FILE`, `SSL_CERT_DIR`, TLS key logging or Git certificate override was active in the diagnostic process.
- **Other clients.** Git for Windows 2.51.0.windows.1 had Schannel configured and no Git proxy setting. Windows curl with Schannel returned HTTP 200 and verification result 0. The project's [history helper](../replication/history.py) masks system and global Git configuration and forces verification. Its effective backend cannot be inferred from ordinary Git settings. Neither Git nor Schannel performs the collector's Python REST handshake. The Git CA file here supplies trust anchors to Python OpenSSL.
- **Issuer paths.** Verified probes showed a GitHub leaf through Sectigo Public Server Authentication CA DV E36 and a cross-signed Sectigo Public Server Authentication Root E46. Windows-loaded Python had two USERTrust ECC Certification Authority candidates, one self-signed and one issued by AAA Certificate Services. A successful default path ended at self-signed USERTrust ECC. The explicit Git bundle furnished a self-signed E46 anchor.
- **Offline control.** Using the public chain from a verified connection, Git's OpenSSL 3.2.4 `verify` checked the same leaf, hostname, server purpose and intermediates twice. The PEM trust files contained the same 79 CAs. Only the two USERTrust positions changed. Cross-signed first gave error 2 at depth 3. Self-signed first succeeded. This demonstrates a path-building ambiguity in that verifier. Python uses a different OpenSSL version, and its displayed order did not predict the live outcome. The internal selection mechanism and the original failures remain uncertain.

## Reproduce the safe check

Use the pinned environment and the same Windows account. Supply `GITHUB_TOKEN` through the local secret mechanism in a fresh process. Keep credentials out of commands, shell history, reports and Git. The diagnostic has a fixed URL, issues one request and stops on failure. The following PowerShell sequence checks five independent processes, stopping immediately on any failed check.

```powershell
foreach ($trial in 1..5) {
    python -m experiments.replication.tls_check --profile git-windows
    if ($LASTEXITCODE -ne 0) { throw 'Stop and inspect the sanitized diagnostic' }
    if ($trial -lt 5) { Start-Sleep -Seconds 1 }
}
```

For one default comparison use `python -m experiments.replication.tls_check --profile system`. The [diagnostic](../replication/tls_check.py) prints only the profile, available status and sanitized failure fields. A successful quota response checks the transport and authenticated quota class. It cannot certify repository access, future quota, Git transfer, pagination or coverage.

The recovery profile reads `C:\Program Files\Git\mingw64\etc\ssl\certs\ca-bundle.crt` from the installed Git distribution (229,042 bytes, 150 CAs). The reviewed SHA-256 is `3e68a959493625de324485c7e0314e68688af96b6efdfd80fb7f99e804493459`. Python loads the checked PEM bytes as a single trust source. This avoids merging Windows trust candidates via default loading. A changed or missing file, unexpected CA count, key logging setting or unsupported platform stops this profile. Reassess a changed bundle before use. The digest identifies the tested file and does not guarantee future CA freshness. No certificate was installed and no persistent settings changed.

The [transport](../replication/transport.py) retains a fixed exception type, a recognized OpenSSL reason symbol and bounded numeric verification code when available. It discards free text, unknown reason strings, certificate contents and headers from TLS errors. Certificate and unknown TLS failures stay terminal. Only the existing specific abrupt EOF classification remains a transient interruption, subject to the existing budget. [TLS tests](../../tests/test_replication_tls.py) and [recovery tests](../../tests/test_replication_recovery.py) run offline.

**Scope at the end of diagnostics.** The investigation used non-study endpoints only. No replication window had yet been verified. The author later approved the [amendment](../../docs/replication_recovery_r1.md) and separately authorized the [recovery campaign](../stage6b3b/README.md).
