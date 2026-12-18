"""Reproduce the Stage 5B coverage report offline from private v2 snapshots."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

from nir_devprofiles.__main__ import data_path, main as cli, read_snapshot
from nir_devprofiles.github_api import SHA, iso_utc, positive_id, query_bounds, utc_instant
from nir_devprofiles.volume import coverage


CASES = ("pallets/flask", "pytest-dev/pytest")
BOUNDS = ("2026-06-01T00:00:00Z", "2026-07-27T00:00:00Z", "2026-09-21T00:00:00Z")
EXCLUSIONS = ("missing_sha", "duplicate", "invalid_date", "out_of_window",
              "unlinked_author", "bot", "invalid_record")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_tip(folder, repo):
    """Keep only the public repository identity and verified HEAD observation."""
    tip = json.loads(data_path(folder / "tip.json", ".json").read_bytes())
    sha = tip["sha"]
    remote = f"https://github.com/{repo}.git"
    require(tip["canonical"] == repo == tip["repo"] and positive_id(tip["repo_id"])
            and tip["visibility"] == "public" and tip["private"] is False
            and tip["fork"] is False, "Unexpected case identity or visibility")
    require(tip["remote"] == remote and tip["command"] == f"git ls-remote --symref {remote} HEAD"
            and tip["default_branch"] == "main" and SHA.fullmatch(sha)
            and tip["advertisement"] == ["ref: refs/heads/main\tHEAD", f"{sha}\tHEAD"],
            "Invalid Stage 5B default-branch observation")
    return {"repo": repo, "repo_id": tip["repo_id"], "visibility": "public", "fork": False,
            "default_branch": "main", "sha": sha, "observed_at": iso_utc(tip["observed_at"]),
            "metadata_retrieved_at": iso_utc(tip["metadata_retrieved_at"])}


def verify_window(path, tip, start, end):
    records, manifest = read_snapshot(path)
    endpoint = "https://api.github.com/repos/" + tip["repo"]
    expected = {
        "repo": tip["repo"], "repo_id": tip["repo_id"], "repository_endpoint": endpoint,
        "commits_endpoint": endpoint + "/commits", "default_branch_at_retrieval": tip["default_branch"],
        "api_version": "2022-11-28", "start_utc": start, "end_utc": end, "page_limit": 10,
        "query": {"sha": tip["sha"], "per_page": 100,
                  **query_bounds(utc_instant(start), utc_instant(end))},
    }
    for key, value in expected.items():
        require(manifest.get(key) == value, f"{path.name} disagrees with frozen {key}")
    require(manifest.get("data_kind", "collected") == "collected", "Unexpected data kind")
    require(utc_instant(tip["metadata_retrieved_at"]) <= utc_instant(tip["observed_at"])
            <= utc_instant(manifest["retrieved_at"]), "Inconsistent retrieval order")
    counts = manifest["counts"]
    require(set(counts) == {*EXCLUSIONS, "retained"}, "Unexpected exclusion categories")
    require(all(row["committed_at"].endswith("Z") for row in records), "Expected UTC timestamps")
    unknown = sum(row["author_type"] is None for row in records)
    missing = sum(row["authored_at"] is None for row in records)
    require(unknown == manifest["retained_unknown_type"]
            and missing == manifest["retained_missing_author_date"], "Diagnostic count mismatch")
    summary = {
        "retrieved_at": iso_utc(manifest["retrieved_at"]), "coverage": manifest["coverage"],
        "pages_fetched": manifest["pages_fetched"], "received": manifest["received"],
        "excluded": {key: counts[key] for key in EXCLUSIONS}, "retained": len(records),
        "retained_unknown_type": unknown, "retained_missing_author_date": missing,
        "multi_parent_commits": sum(row["parent_count"] > 1 for row in records),
    }
    return records, manifest["snapshot_sha256"], summary


def replay_features(path, destination, snapshot_hash):
    """Run the existing feature command twice. Keep both CSVs and audits private."""
    files = [destination / f"{path.stem}{suffix}.csv" for suffix in ("", "-repeat")]
    for target in files:
        cli(["features", "--input", str(path), "--out", str(target)])
        audit = json.loads(target.with_suffix(".audit.json").read_bytes())
        require(audit["snapshot_sha256"] == snapshot_hash
                and audit["features_sha256"] == hashlib.sha256(target.read_bytes()).hexdigest(),
                "Feature audit mismatch")
    require(files[0].read_bytes() == files[1].read_bytes(), "Feature replays differ")
    with files[0].open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def summarize_case(root, out, repo):
    name = repo.split("/")[1]
    folder = root / name
    tip = read_tip(folder, repo)
    windows, populations, seen = {}, [], set()
    for i, window in enumerate(("w1", "w2")):
        path = data_path(folder / f"{window}.jsonl", ".jsonl")
        records, digest, summary = verify_window(path, tip, BOUNDS[i], BOUNDS[i + 1])
        commits = {row["sha"].lower() for row in records}
        require(seen.isdisjoint(commits), "Commit overlap between windows")
        seen.update(commits)
        rows = replay_features(path, out / name, digest)
        accounts = {(int(row["repo_id"]), int(row["author_id"])) for row in rows}
        require(len(accounts) == len(rows) and accounts == {
            (row["repo_id"], row["author_id"]) for row in records}, "Feature identity mismatch")
        counts = [int(row["observed_commit_count"]) for row in rows]
        merges = sum(int(row["observed_merge_commit_count"]) for row in rows)
        require(all(c >= 1 for c in counts) and sum(counts) == len(records)
                and merges == summary["multi_parent_commits"], "Feature counts disagree with snapshot")
        populations.append(accounts)
        windows[window] = {**summary, "eligible_accounts": len(rows),
                           "one_commit": counts.count(1), "repeat_commits": sum(c > 1 for c in counts)}
    first, second = populations
    return {**tip, "windows": windows, "accounts": coverage(first, second, len(first & second))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="Local Stage 5B snapshot directory")
    parser.add_argument("--out", type=Path, required=True, help="Fresh replay directory under data/")
    args = parser.parse_args()
    output = data_path(args.out / "summary.json", ".json")
    output.parent.mkdir(parents=True, exist_ok=False)
    cases = [summarize_case(args.root, output.parent, repo) for repo in CASES]
    report = {
        "dataset_version": "stage5b-v1", "protocol_version": "1.0", "schema_version": 2,
        "api_version": "2022-11-28", "per_page": 100, "max_pages": 10,
        "windows": {w: {"start_utc": BOUNDS[i], "end_utc": BOUNDS[i + 1],
                        **query_bounds(utc_instant(BOUNDS[i]), utc_instant(BOUNDS[i + 1]))}
                    for i, w in enumerate(("w1", "w2"))},
        "cases": cases,
    }
    with output.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(report, stream, indent=2, sort_keys=True, allow_nan=False)
        stream.write("\n")


if __name__ == "__main__":
    main()
