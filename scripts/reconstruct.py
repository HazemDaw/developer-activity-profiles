"""Independent, fixed-pin reconstruction. No CLI network access without explicit approval."""
import argparse
from contextlib import contextmanager
from functools import partial
from hashlib import sha256
import json
import os
import subprocess

from experiments.replication.acquire import metadata
from experiments.replication.config import (
    CASES, PROJECT, WINDOWS, Case, encode, read, save, seal, utc_now, verify,
)
from experiments.replication.history import sha_digest
from experiments.replication.synthetic import Fixture, fake_metadata
from experiments.replication.transport import Client, Response, github_get, verified_context
from experiments.replication.verify import check_window, diagnostics
from experiments.stage5b_validate import CASES as FIRST, require
from nir_devprofiles.github_api import (
    API_VERSION, GitHubAPIError, SHA, classify_commit, collect_commit_records, query_bounds, utc_instant,
)
from nir_devprofiles.volume import window_provenance
from scripts.component_comparison import original_runs, supplement
from scripts.reconstruction_checks import MANIFEST, check_sources, published_checks, retained_signature
from scripts.reconstruction_git import HistoryError, check_graph, fetch_history
from scripts.stage6d import reproduce

EXP = PROJECT / "experiments"
OUT = PROJECT / "data/reconstruction-v1"
LIMIT = 852  # Two metadata lookups per case, plus 2 * (2 * 10 + 4 * 100) pages.


@contextmanager
def without_api_token():
    """Keep the CLI's REST credential out of local Git checks in this serial driver."""
    token = os.environ.pop("GITHUB_TOKEN", None)
    try:
        yield
    finally:
        if token is not None:
            os.environ["GITHUB_TOKEN"] = token


def plan():
    first = read(EXP / "stage5b_v1.json")["cases"]
    pins = read(MANIFEST)["pins"]
    require(tuple(c["repo"] for c in first) == FIRST and
            set(pins) == {*FIRST, *(c.repo for c in CASES)}, "Wrong case list")
    cases = []
    for item in first:
        require(pins[item["repo"]] == item["sha"], "Original pin differs")
        cases.append(Case(item["repo"], item["repo_id"], ""))
    return [(c, pins[c.repo], 10 if c.repo in FIRST else 100) for c in (*cases, *CASES)]


def lookup(case, data):
    if case.repo not in FIRST:
        return metadata(case, data)
    if not (isinstance(data, dict) and data.get("full_name") == case.repo
            and type(data.get("id")) is int and data["id"] == case.repo_id
            and data.get("default_branch") == "main" and data.get("visibility") == "public"
            and data.get("private") is False and data.get("archived") is False
            and data.get("fork") is False):
        raise GitHubAPIError("Repository metadata differs")
    return {"id": case.repo_id, "default_branch": "main", "private": False}


def acquire_window(case, pin, cap, window, client, events):
    """Run the original collector and independently retain the pre-exclusion set in memory."""
    bounds = WINDOWS[window]
    start, end = map(utc_instant, bounds)
    before, seen = {}, set()

    def fetch(url):
        if client.total >= LIMIT:
            raise GitHubAPIError("Independent request budget exhausted")
        data = client.request(url, events, cap + 1)
        if url == case.endpoint:
            return lookup(case, data)
        if isinstance(data, list):
            for item in data:
                kind, _ = classify_commit(item, case.repo_id, seen, start, end)
                if kind in {"retained", "unlinked_author", "bot"}:
                    require(isinstance(item.get("parents"), list), "Missing parents")
                    before[item["sha"].lower()] = {
                        "committed_at": item["commit"]["committer"]["date"],
                        "parent_count": len(item["parents"])}
        return data

    rows, m = collect_commit_records(case.repo, *bounds, pinned_sha=pin, fetch=fetch,
                                     per_page=100, max_pages=cap)
    # Never persist arbitrary messages, headers, raw GitHub payloads or credentials.
    require(m["coverage"] == "complete" and "error" not in m, "Incomplete or truncated window")
    m.update(before_exclusions=sha_digest(before),
             snapshot_sha256=sha256(b"".join(map(encode, rows))).hexdigest())
    return {"manifest": m, "records": rows}, before


def acquire_case(case, pin, cap, client, history, events):
    require(SHA.fullmatch(pin) and cap == (10 if case.repo in FIRST else 100), "Wrong pin or cap")
    windows, included = {}, {}
    for w in WINDOWS:
        events[w] = []
        windows[w], included[w] = acquire_window(case, pin, cap, w, client, events[w])
    require(included["w1"].keys().isdisjoint(included["w2"]), "Cross-window overlap")
    proof = check_graph(history(case, pin), pin, included)
    return {"windows": windows, "proof": proof, "events": events}


def validate(case, pin, cap, packet):
    proof = packet["proof"]
    require(proof["pin"] == pin and proof["reachable"] > 0, "Invalid pinned proof")
    windows, audits = {}, {}
    for w, bounds in WINDOWS.items():
        data, events = packet["windows"][w], packet["events"][w]
        m, rows = data["manifest"], data["records"]
        repo_id, sha, start, end = window_provenance(m)
        require((repo_id, sha) == (case.repo_id, pin)
                and (m["start_utc"], m["end_utc"]) == tuple(bounds)
                and m["query"] == dict(sha=pin, per_page=100, **query_bounds(start, end))
                and m["repo"] == case.repo and m["repository_endpoint"] == case.endpoint
                and m["commits_endpoint"] == case.endpoint + "/commits"
                and m["default_branch_at_retrieval"] == "main" and m["api_version"] == API_VERSION
                and m["page_limit"] == cap and len(events) == m["pages_fetched"] + 1
                and all(e.get("status") == 200 and not e.get("error") for e in events),
                "Pin, page, bounds or request mismatch")
        content = b"".join(map(encode, rows))
        counts = m["counts"]
        require(proof["windows"][w] == m["before_exclusions"]
                and m["before_exclusions"]["count"] == sum(counts[k] for k in
                                                            ("retained", "bot", "unlinked_author"))
                and sha256(content).hexdigest() == m["snapshot_sha256"]
                and len(rows) == counts["retained"] == len({r["sha"] for r in rows}),
                "History coverage or retained records differ")
        if case.repo in FIRST:
            require(all(r["repo_id"] == repo_id and start <= utc_instant(r["committed_at"]) < end
                        and type(r["author_id"]) is int and r["author_id"] > 0
                        and SHA.fullmatch(r["sha"]) and type(r["parent_count"]) is int
                        and r["parent_count"] >= 0 for r in rows), "Invalid original-case record")
        else:
            require(check_window(case, w, pin, m, content, proof, len(events)) == rows,
                    "Replication records differ")
        windows[w] = rows
        audits[w] = dict(diagnostics(m), verified=True)
    require({r["sha"] for r in windows["w1"]}.isdisjoint(r["sha"] for r in windows["w2"]),
            "Retained overlap")
    return windows, audits


def check_published(case, packet, audits):
    """Compare every common coverage field, including the original lower page limits."""
    if case.repo not in FIRST:
        published = read(EXP / "stage6b3b/coverage.json")["cases"][case.repo]
        require(published["reachable"] == packet["proof"]["reachable"], "Reachability changed")
        for w, audit in audits.items():
            previous = published["windows"][w]
            require(all(previous[k] == v for k, v in audit.items())
                    and previous["git_pre_exclusion"] == packet["proof"]["windows"][w]["count"],
                    "Replication audit changed")
        return audits
    previous = next(c for c in read(EXP / "stage5b_v1.json")["cases"] if c["repo"] == case.repo)
    proof = read(EXP / "stage5c/coverage.json")[case.name]
    require(proof["total_reachable_commits"] == packet["proof"]["reachable"], "History size differs")
    for w, audit in audits.items():
        old = previous["windows"][w]
        require(audit["counts"] == dict(old["excluded"], retained=old["retained"])
                and all(old[k] == v for k, v in audit.items() if k not in ("counts", "verified"))
                and proof[w]["commits_before_identity_filter"] == packet["proof"]["windows"][w]["count"],
                "Original window audit changed")
    return read(EXP / "stage5c" / (case.name + ".json"))


def reconstruct(packets):
    """No historical run directories, attempt receipts or private files are read here."""
    inputs = {}
    number = 0
    for case, pin, cap in plan():
        packet = packets[case.repo]
        windows, audits = validate(case, pin, cap, packet)
        for w in WINDOWS:
            for event in packet["events"][w]:
                number += 1
                require(event["request"] == number <= LIMIT, "Request sequence differs")
        inputs[case.repo] = case.repo_id, windows, check_published(case, packet, audits)
    require(set(packets) == set(inputs), "Unexpected reconstruction cases")
    signature = retained_signature({k: v[1] for k, v in inputs.items()})
    require(signature == read(MANIFEST)["retained_signature"], "Retained input signature differs")
    # Uses Stage 6D's comparison function, never its original-archive entry point.
    runs = reproduce(inputs)
    results = {k: supplement(runs[k], v[1]) for k, v in inputs.items()}
    require(results == read(EXP / "stage6d/results.json")["cases"], "Supplementary results differ")
    return number


def demo():
    """Distinct invented histories. Never select a real transport in this path."""
    completed = 0
    for i, (case, _, cap) in enumerate(plan()):
        fixture = Fixture((1, 10, 12, 9, 52, 14)[i], 1000 * i)

        def fake(url):
            return Response(200, {}, fake_metadata(case) if url == case.endpoint else fixture.page(url))

        packet = acquire_case(case, fixture.pin, cap, Client(fake),
                              lambda *_: reversed(fixture.lines), {})
        windows, _ = validate(case, fixture.pin, cap, packet)
        runs, _ = original_runs(case.repo_id, windows)
        output = supplement(runs, windows)
        completed += len(output["primary"]["temporal"]["differences"]) == 3
    return completed


def replay_private(path, source):
    receipt = read(path / "receipt.json")
    root = path / "inputs"
    require(root.resolve() == root and receipt["source"]["source_sha256"] == source["source_sha256"]
            and receipt["source"]["dependencies"] == source["dependencies"]
            and receipt["manifest"] == read(MANIFEST), "Independent receipt differs")
    verify(root, receipt["inventory"])
    packets = {case.repo: read(root / (case.name + ".json")) for case, _, _ in plan()}
    total = reconstruct(packets)
    verify(root, receipt["inventory"])
    require(total == receipt["requests"], "Independent traffic audit differs")
    return total


def campaign(client, history, source, path):
    """One reservation. A failed operation is final for this validation."""
    path.mkdir(parents=True, exist_ok=False)
    root = path / "inputs"
    save(path / "start.json", {"time": utc_now(), "revision": source["code_revision"]})
    phase, current, events = "start", None, {}
    try:
        for case, pin, cap in plan():
            current, events = case.repo, {}
            phase = "metadata, commits or pinned history"
            packet = acquire_case(case, pin, cap, client, history, events)
            save(root / (case.name + ".json"), packet)
            phase = "coverage"
            _, audits = validate(case, pin, cap, packet)
            check_published(case, packet, audits)
        phase = "sealing"
        save(path / "receipt.json", {"source": source, "requests": client.total, "end": utc_now(),
                                     "manifest": read(MANIFEST), "inventory": seal(root)})
        phase, current = "comparison with published evidence", None
        total = replay_private(path, source)
        save(path / "match.json", {"requests": total, "time": utc_now()})
        return total
    except Exception as exc:
        # The event ledger contains only transport diagnostics, never the API response.
        failure = {"phase": phase, "case": current, "time": utc_now(),
                   "requests": client.total, "events": events, "exception": type(exc).__name__}
        if isinstance(exc, HistoryError):
            failure["git"] = exc.report
        save(path / "failure.json", failure)
        if isinstance(exc, HistoryError):
            raise
        raise ValueError(f"Independent validation stopped at {phase}. Preserve this attempt.") from None


def live(source):
    require(not source["dirty"] and os.environ.get("GITHUB_TOKEN", "").strip(),
            "Use a clean checkout and a token supplied privately")
    require(OUT.resolve() == OUT and not OUT.exists() and not OUT.is_symlink(),
            "Independent validation already reserved or unsafe path")
    with without_api_token():
        require(subprocess.run(["git", "check-ignore", "-q", "data/reconstruction-v1/inputs/a.json"],
                               capture_output=True).returncode == 0
                and not subprocess.check_output(["git", "ls-files", "data/reconstruction-v1"],
                                                stderr=subprocess.PIPE),
                "Private output must be ignored")
    profile = "git-windows" if os.name == "nt" else "system"
    verified_context(profile)
    return campaign(Client(partial(github_get, profile=profile)), fetch_history, source, OUT)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("check", "demo", "live", "replay"))
    parser.add_argument("--independent-validation-authorized", action="store_true")
    args = parser.parse_args()
    if (args.mode == "live") != args.independent_validation_authorized:
        parser.error("Live validation requires separate explicit authorization. Use demo for offline checks.")
    with without_api_token():
        source = check_sources()
    require(len(plan()) == 6, "Missing case")
    if args.mode == "check":
        print("Verified published arithmetic, including repeated populations:", published_checks())
        print("Verified dependency pins, source and report fingerprints, and six reconstruction pins.")
    elif args.mode == "demo":
        print("Six invented histories verified offline. Fully eligible synthetic comparisons:", demo())
    else:
        require(OUT.resolve() == OUT, "Unsafe private path")
        calls = live(source) if args.mode == "live" else replay_private(OUT, source)
        print("Independent reconstruction matched published evidence. REST requests:", calls)
        print("Historical identities and private receipt bytes are not certified.")


if __name__ == "__main__":
    try:
        main()
    except HistoryError as exc:
        print(json.dumps(exc.report, sort_keys=True))
        raise SystemExit("Independent history check stopped. Preserve the attempt.") from None
