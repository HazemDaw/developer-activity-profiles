"""Descriptive features of one collected window and identity matching across windows."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from .github_api import positive_id, utc_instant


FEATURE_FIELDS = ("repo_id", "author_id", "observed_commit_count", "observed_active_days",
                  "observed_merge_commit_count", "commits_per_observed_date")


@dataclass
class Activity:
    commits: int = 0
    days: set[date] = field(default_factory=set)
    merges: int = 0


def build_developer_features(records: list[dict]) -> tuple[list[dict], dict]:
    """Aggregate minimized v2 records for a single window in deterministic ID order."""
    seen = set()
    groups = {}
    for record in records:
        if not positive_id(record.get("repo_id")) or not positive_id(record.get("author_id")):
            raise ValueError("Numeric repo_id and author_id required. Recollect legacy snapshots.")
        commit = (record["repo_id"], record["sha"])
        if commit in seen:
            continue
        seen.add(commit)
        day = utc_instant(record["committed_at"]).date()
        parents = record.get("parent_count")
        if type(parents) is not int or parents < 0:
            raise ValueError("Expected a nonnegative integer parent_count")
        group = groups.setdefault((record["repo_id"], record["author_id"]), Activity())
        group.commits += 1
        group.days.add(day)
        group.merges += parents > 1
    rows = []
    for (repo_id, author_id), group in sorted(groups.items()):
        rows.append({
            "repo_id": repo_id, "author_id": author_id, "observed_commit_count": group.commits,
            "observed_active_days": len(group.days), "observed_merge_commit_count": group.merges,
            "commits_per_observed_date": group.commits / len(group.days),
        })
    return rows, {"input_records": len(records), "duplicate": len(records) - len(seen),
                  "unique_commits": len(seen), "contributors_output": len(rows)}


def pair_windows(first: list[dict], second: list[dict]) -> list[tuple[dict, dict]]:
    """Align two build_developer_features outputs on returning repository/account IDs."""
    def index(rows):
        indexed = {}
        for row in rows:
            key = row["repo_id"], row["author_id"]
            if key in indexed:
                raise ValueError("Expected one feature row per repository/account per window")
            indexed[key] = row
        return indexed

    left, right = index(first), index(second)
    return [(left[key], right[key]) for key in sorted(left.keys() & right.keys())]
