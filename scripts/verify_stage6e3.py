"""Check the published recovery ledger and scores offline. No private evidence is opened."""
from experiments.replication.config import PROJECT, read
from experiments.stage5b_validate import require
from scripts.reconstruction_checks import MANIFEST, check_sources, published_checks
from scripts.stage6d import RAW_E1

ROOT = PROJECT / "experiments"
REPORT = ROOT / "stage6e3/validation.json"


def audit_ledger(record):
    previous = read(ROOT / "stage6e1/validation.json")
    ledger, campaign = record["ledger"], record["campaign"]
    prior = dict(campaigns=previous["campaigns_started"], study_rest=previous["study_rest"],
                 git_cases=previous["git_cases_charged"], walks_completed=previous["traversals"],
                 retries=previous["retries"])
    require(ledger["prior"] == prior, "Prior charges changed")
    cases = previous["published_reference"]
    require(campaign["matched_reference"] == cases and cases.keys() == read(MANIFEST)["pins"].keys(),
            "Case or window reference differs")
    windows = [case["windows"][w] for case in cases.values() for w in ("w1", "w2")]
    pages = sum(item["pages"] for item in windows)
    require(campaign["metadata_requests"] == campaign["verified_windows"] == len(windows)
            and campaign["commit_pages"] == pages
            and campaign["pre_exclusion"] == sum(w["before"] for w in windows)
            and campaign["retained"] == sum(w["retained"] for w in windows),
            "Window totals differ")
    new = dict(campaigns=1, study_rest=len(windows) + pages, git_cases=len(cases),
               walks_completed=len(cases), retries=0)
    require(ledger["recovery"] == new and record["offline"]["new_requests"] == 0,
            "Recovery charges differ")
    cumulative = {k: v + prior[k] for k, v in new.items()}
    limits = dict(campaigns=1, study_rest=4 * 11 + 8 * 101, git_cases=6, retries=0)
    require(ledger["cumulative"] == cumulative and ledger["restart_authorized"] is False
            and ledger["additional_limits"] == limits
            and ledger["cumulative_limits"] == {k: v + prior[k] for k, v in limits.items()}
            and all(new[k] <= v for k, v in limits.items()), "Authorization or cumulative charge differs")


def audit_populations(reference):
    """Reconcile the matched reference with the original published coverage and analyses."""
    first = read(ROOT / "stage5c/coverage.json")
    release = {row["repo"]: row for row in read(ROOT / "stage5b_v1.json")["cases"]}
    extension = read(ROOT / "stage6b3b/coverage.json")["cases"]
    cases = read(ROOT / "stage6d/results.json")["cases"]
    for repo, item in reference.items():
        primary = cases[repo]["primary"]
        if repo in release:
            proof = first[repo.split("/")[1]]
            reachable = proof["total_reachable_commits"]
            windows = release[repo]["windows"]
            before = {w: proof[w]["commits_before_identity_filter"] for w in windows}
        else:
            reachable = extension[repo]["reachable"]
            windows = extension[repo]["windows"]
            before = {w: row["git_pre_exclusion"] for w, row in windows.items()}
        require(item["reachable"] == reachable and item["returning"] == primary["coverage"]["returning"],
                "History or returning population differs")
        for w in ("w1", "w2"):
            expected = dict(before=before[w], pages=windows[w]["pages_fetched"],
                            retained=primary[w]["retained"], eligible=primary[w]["accounts"])
            require(item["windows"][w] == expected, "Window differs")


def audit(record):
    audit_ledger(record)
    cases = record["campaign"]["matched_reference"]
    audit_populations(cases)
    scores = published_checks()
    # Four paired populations per case and ten scheduled W1 seeds for each K-Means model.
    slots = len(cases) * 4 * 3
    omitted = dict(temporal=slots - sum(scores[k] for k in ("A", "B", "C")),
                   contrasts=slots - sum(scores[k] for k in ("B-A", "C-B", "C-A")),
                   initialization=len(cases) * 20 - scores["original_seeds"] - scores["seeds"])
    checks = record["checks"]
    require(checks["eligible"] == scores and checks["omitted"] == omitted
            and checks["raw_e1_sha256"] == RAW_E1, "Published comparisons differ")
    # Guard the reporting boundary even when all numerical checks pass.
    offline = record["offline"]
    skipped = ("stage5c/flask", "stage5c/pytest", "stage6a/results", "stage6d/results")
    byte_status = {f"{name}.json": "not_reached" for name in skipped}
    byte_status["stage6b4/results.json"] = "different"
    require(offline["extra_public_byte_check"] == byte_status and offline["wrapper_exit"] == 1
            and offline["driver"] == "match" and record["external_reviewer_attestation"] is False
            and checks["historical_identities_certified"] is False,
            "Recovery evidence boundary changed")


if __name__ == "__main__":
    check_sources()
    audit(read(REPORT))
    print("Published ledger, populations and score counts reconcile. Private execution is not attested.")
