"""One proposed R1 campaign. Read only the failed private receipts before any network I/O."""
from hashlib import sha256
import os

from experiments.stage5b_validate import require
from .config import CASES, FAILED_CAPTURE, RECOVERY_CAPTURE, encode, private_path, read
from .transport import GIT_CA_SHA256, verified_context
from .verify import checked_run, validate_case

ORIGINAL_REVISION = "28096083cbd2d0d521ed5c1b8267e64b526b9638"
# SHA-256 of encode(source_sha256) for the 22 public source files at ORIGINAL_REVISION.
ORIGINAL_SOURCES = "e0db55a6b0f225569e40360bfd1fefa82981ad761df3b04ba20d82535c160d2b"


def prior_ledger(root, source):
    """Match the sealed failure audit to the original code and the current E1.0 pins."""
    previous = read(root / "run.json")["source"]
    require(previous["code_revision"] == ORIGINAL_REVISION and previous["dirty"] is False
            and sha256(encode(previous["source_sha256"])).hexdigest() == ORIGINAL_SOURCES,
            "Unexpected original source")
    expected = dict(source, source_sha256=previous["source_sha256"])
    run = checked_run(root, expected, synthetic=False)
    require(run["requests"] == len(CASES) and run["exit_code"] == 1 and "recovery" not in run,
            "Unexpected original ledger")
    for number, case in enumerate(CASES, 1):
        folder = root / case.name
        require(set(read(folder / "checksums.json")) == {"eligibility-1/attempt.json", "status.json"},
                "Unexpected prior evidence")
        require(validate_case(folder, case, run["cases"][case.repo]) == ({}, {}, ["Eligibility check failed"]),
                "Prior acquisition advanced beyond eligibility")
        status = read(folder / "status.json")
        receipt = read(folder / "eligibility-1/attempt.json")
        event, = receipt["events"]
        require(status["attempts"] == {"eligibility": 1} and status["requests"] == status["exit_code"] == 1
                and event["request"] == number and event["retryable"] is False and "status" not in event
                and event["error"] == receipt["error"] == "TLS failure", "Unexpected prior request")
    return {"amendment": "E1.0-R1", "prior_requests": run["requests"],
            "prior_run_sha256": (root / "run.sha256").read_text("ascii"),
            "profile": "git-windows", "ca_sha256": GIT_CA_SHA256}


def prepare(path, source):
    require(path == private_path(RECOVERY_CAPTURE) and not path.exists(),
            "Use the fixed, unused R1 destination")
    require(not source["dirty"], "Capture requires a clean revision")
    ledger = prior_ledger(private_path(FAILED_CAPTURE), source)
    require(os.environ.get("GITHUB_TOKEN", "").strip(), "Authenticated recovery required")
    verified_context(ledger["profile"])
    return ledger
