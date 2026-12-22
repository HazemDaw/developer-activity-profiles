"""Replay S1.0 offline from verified private archives. No acquisition fallback."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from experiments.replication.analysis import tally
from experiments.replication.config import (
    CASES, FAILED_CAPTURE, PROJECT, RECOVERY_CAPTURE, encode, inventory, private_path,
    provenance, read, save,
)
from experiments.replication.verify import validate_case
from experiments.stage5b_validate import CASES as FIRST_CASES, require
from experiments.stage6a.__main__ import REPORTS, ROOT, load_case, verify_inventory
from nir_devprofiles.__main__ import data_path
from scripts.component_comparison import original_runs, supplement
from scripts.verify_stage6b3b import REPORT, audit
from scripts.verify_stage6b4 import RESULTS, public_copy, verify_case

FREEZE = "1595315d0fc76d659d5f56c945d1522588878f2c"
PROTOCOL = PROJECT / "docs/supplementary_component_protocol.md"
ORIGINAL = PROJECT / "experiments/stage6a/results.json"
DIGESTS = {
    PROTOCOL: "2942a653d7a13507eec6ce63b58b750d751b17d675a845087ab7f6e1138ddbf1",
    ORIGINAL: "6dd5ee84164e1b2c22bb8c1446451686435d39982c79cd459ae73d2b5d72b2bd",
    RESULTS: "573a5e2d6a0dd53b8c964133a4650428b6ba813773cea7273cf010bebb333b47",
}
RAW_E1 = "681caed4faafaf609196d9f5af662699ccfecf3e510a89d8158727d06a40e7eb"


def text_digest(path):
    return sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def verify_inputs():
    """Read only. Compare exact private inventories across the execution boundary."""
    require(Path.cwd().resolve() == PROJECT, "Run from the project root")
    require(all(text_digest(p) == digest for p, digest in DIGESTS.items()),
            "Frozen protocol or reference aggregate changed")
    original = verify_inventory(ROOT)
    require(audit() == read(REPORT), "Published coverage differs from sealed evidence")
    return original, inventory(private_path(FAILED_CAPTURE)), inventory(private_path(RECOVERY_CAPTURE))


def validated_inputs():
    # Keep the original Stage 6A hash policy for tracked source files only.
    hashes = {p.as_posix(): text_digest(p) for p in Path("nir_devprofiles").glob("*.py")}
    release = read(REPORTS.parent / "stage5b_v1.json")["cases"]
    require(tuple(case["repo"] for case in release) == FIRST_CASES, "Original cases differ")
    coverage = read(REPORTS / "coverage.json")
    inputs = {}
    for case in release:
        repo = case["repo"]
        repo_id, windows, published = load_case(case, hashes)
        proof = coverage[repo.split("/")[1]]
        require(not proof["shallow"] and proof["unresolved_parents"] == 0,
                "Incomplete original history")
        for w, rows in windows.items():
            item = proof[w]
            require(item["counts_match"] and item["retained"] == len(rows)
                    and item["commits_before_identity_filter"] == case["windows"][w]["received"]
                    and all(item[k] == 0 for k in ("api_only", "git_only", "timestamp_disagreements",
                                                   "retained_symmetric_difference")),
                    "Original pinned coverage mismatch")
        inputs[repo] = (repo_id, windows, published)
    root = private_path(RECOVERY_CAPTURE)
    receipts = read(root / "run.json")["cases"]
    for case in CASES:
        windows, audits, reasons = validate_case(root / case.name, case, receipts[case.repo])
        require(not reasons and set(windows) == {"w1", "w2"}, "Incomplete E1.0 case")
        inputs[case.repo] = (case.repo_id, windows, audits)
    return inputs


def reproduce(inputs):
    """Match A and C, including filtered and common-population comparisons."""
    runs, original, replication = {}, {}, {}
    for repo in FIRST_CASES:
        repo_id, windows, expected = inputs[repo]
        runs[repo], original[repo] = original_runs(repo_id, windows)
        require({**runs[repo]["primary"].report, "data_kind": "collected"} == expected,
                "Stage 5C primary mismatch")
    require({"cases": original, "protocol": "1.0"} == read(ORIGINAL), "Stage 6A mismatch")

    for case in CASES:
        repo_id, windows, audits = inputs[case.repo]
        pair, report = original_runs(repo_id, windows)
        private = {k: {w: list(rows.values()) for w, rows in run.tables.items()}
                   for k, run in pair.items()}
        verify_case(case, windows, private, report)
        eligible = "kmeans_minus_volume" in report["primary"]["temporal"]
        report.update(status="evaluated" if eligible else "inconclusive", audits=audits)
        replication[case.repo] = report
        runs[case.repo] = pair
    raw = {"protocol": "E1.0", "synthetic": False, "cases": replication,
           "primary_tally": tally(replication)}
    require(sha256(encode(raw)).hexdigest() == RAW_E1 and public_copy(raw) == read(RESULTS),
            "Stage 6B.4 raw or public aggregate mismatch")
    return runs


def replay():
    before = verify_inputs()
    try:
        inputs = validated_inputs()
        runs = reproduce(inputs)
        cases = {repo: supplement(pair, inputs[repo][1]) for repo, pair in runs.items()}
        return {"supplement": "S1.0", "design_commit": FREEZE, "post_hoc": True, "cases": cases}
    finally:
        require(verify_inputs() == before, "Archive changed during execution")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    target = data_path(parser.parse_args().out, ".json")
    require(target.parent == PROJECT / "data/stage6d" and not target.exists(),
            "Choose a fresh data/stage6d/*.json path")
    source = provenance(["python", "-m", "scripts.stage6d"])
    print("Software", source["python"], source["dependencies"], "revision", source["code_revision"],
          "dirty", source["dirty"])
    result = replay()
    content = (json.dumps(result, indent=2, sort_keys=True, allow_nan=False) + "\n").encode()
    save(target, content)
    print("Verified original analyses and all archives before and after replay.")
    print("Six supplementary cases. Aggregate SHA-256", sha256(content).hexdigest())


if __name__ == "__main__":
    main()
