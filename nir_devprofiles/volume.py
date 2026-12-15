"""Descriptive comparison of two complete windows for one repository."""
from __future__ import annotations

from collections import Counter
from statistics import median

from .features import pair_windows
from .github_api import SHA, positive_id, query_bounds, utc_instant, utc_text


def window_provenance(manifest):
    """Identify a complete v2 window, including empty windows with no account rows."""
    if not isinstance(manifest, dict) or manifest.get("schema_version") != 2:
        raise ValueError("Expected a complete v2 window")
    if manifest.get("coverage") != "complete":
        raise ValueError(f"Expected complete v2 coverage, got {manifest.get('coverage')!r}")
    repo_id = manifest.get("repo_id")
    query = manifest.get("query")
    pin = query.get("sha") if isinstance(query, dict) else None
    if not positive_id(repo_id) or not isinstance(pin, str) or not SHA.fullmatch(pin):
        raise ValueError("Window requires a numeric repository ID and full pinned SHA")
    start = utc_instant(manifest.get("start_utc"))
    end = utc_instant(manifest.get("end_utc"))
    if start >= end:
        raise ValueError("Window start must precede its end")
    if any(query.get(key) != value for key, value in query_bounds(start, end).items()):
        raise ValueError("Saved API query bounds disagree with the v2 analysis window")
    counts = manifest.get("counts")
    received = manifest.get("received")
    if (not isinstance(counts, dict) or "retained" not in counts
            or any(type(n) is not int or n < 0 for n in counts.values())
            or type(received) is not int or sum(counts.values()) != received):
        raise ValueError("Manifest counts do not reconcile")
    pages = manifest.get("pages_fetched")
    limit = manifest.get("page_limit")
    size = query.get("per_page")
    if not all(type(n) is int and 1 <= n <= 100 for n in (pages, limit, size)):
        raise ValueError("Invalid pagination metadata")
    # The collector stops on the first short page, including a final empty page.
    if (pages > limit or pages != received // size + 1
            or counts.get("invalid_record") or "error" in manifest):
        raise ValueError("Coverage evidence contradicts the complete status")
    return repo_id, pin.lower(), start, end


def account_measures(rows, repo_id, retained):
    """Validate Stage 3 account counts and derive the four proposed measures."""
    if not positive_id(repo_id):
        raise ValueError("Expected a positive numeric repository ID")
    table = []
    seen = set()
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Expected a per-account feature row")
        author = row.get("author_id")
        if not positive_id(author) or not positive_id(row.get("repo_id")) or row["repo_id"] != repo_id:
            raise ValueError("Invalid or mismatched account/repository ID")
        if author in seen:
            raise ValueError("Duplicate repository/account row in a window")
        seen.add(author)
        c, d, m = (row.get(key) for key in
                   ("observed_commit_count", "observed_active_days", "observed_merge_commit_count"))
        if not all(type(value) is int for value in (c, d, m)) or not (c >= d >= 1 and 0 <= m <= c):
            raise ValueError("Expected integer counts with C >= D >= 1 and 0 <= M <= C")
        ratio = c / d
        supplied_ratio = row.get("commits_per_observed_date", ratio)
        if type(supplied_ratio) not in (int, float) or supplied_ratio != ratio:
            raise ValueError("Account ratio differs from C/D")
        table.append({"repo_id": repo_id, "author_id": author, "C": c, "D": d, "C/D": ratio, "M": m})
    if type(retained) is not int or sum(row["C"] for row in table) != retained:
        raise ValueError("Account commit counts must sum to retained snapshot records")
    return sorted(table, key=lambda row: row["author_id"])


def fit_volume_cutoff(w1):
    """Most balanced attainable split of all W1 accounts, keeping ties together."""
    frequencies = Counter(row["C"] for row in w1)
    lower_size = 0
    best_difference = len(w1) + 1
    cutoff = None
    for count in sorted(frequencies)[:-1]:
        lower_size += frequencies[count]
        difference = abs(len(w1) - 2 * lower_size)
        if difference < best_difference:  # Ascending order keeps the smaller cutoff on a tie.
            cutoff = count
            best_difference = difference
    return cutoff


def group_summary(rows):
    medians = {key: median(row[key] for row in rows) if rows else None for key in ("C", "D", "C/D", "M")}
    return {"accounts": len(rows), "medians": medians}


def window_summary(rows, cutoff, start, end):
    one = sum(row["C"] == 1 for row in rows)
    result = {
        **group_summary(rows), "start_utc": utc_text(start), "end_utc": utc_text(end),
        "one_commit": one, "repeat_commits": len(rows) - one, "at_cutoff": None, "groups": None,
    }
    if cutoff is not None:
        result["at_cutoff"] = sum(row["C"] == cutoff for row in rows)
        result["groups"] = {
            "at_or_below": group_summary([row for row in rows if row["C"] <= cutoff]),
            "above": group_summary([row for row in rows if row["C"] > cutoff]),
        }
    return result


def prepare_windows(w1_rows, w1_manifest, w2_rows, w2_manifest):
    """Validate one repository and summarize its volume split before matching accounts."""
    repo_id, tip, start1, end1 = window_provenance(w1_manifest)
    repo2, tip2, start2, end2 = window_provenance(w2_manifest)
    if (repo_id, tip) != (repo2, tip2):
        raise ValueError("Windows must share a repository ID and pinned SHA")
    if end1 != start2 or end1 - start1 != end2 - start2:
        raise ValueError("Expected consecutive W1 and W2 windows of equal duration")
    w1 = account_measures(w1_rows, repo_id, w1_manifest["counts"]["retained"])
    cutoff = fit_volume_cutoff(w1)
    w2 = account_measures(w2_rows, repo_id, w2_manifest["counts"]["retained"])
    kind = w1_manifest.get("data_kind", "collected")
    if kind not in ("collected", "synthetic") or kind != w2_manifest.get("data_kind", "collected"):
        raise ValueError("Both windows must have the same recognized data kind")
    return w1, w2, {
        "data_kind": kind, "repo_id": repo_id, "pinned_sha": tip, "w1_cutoff": cutoff,
        "comparator_status": "available" if cutoff is not None else "unavailable",
        "w1": window_summary(w1, cutoff, start1, end1),
        "w2": window_summary(w2, cutoff, start2, end2),
    }


def coverage(w1, w2, returning):
    return {"w1_only": len(w1) - returning, "returning": returning, "w2_only": len(w2) - returning,
            "returning_fraction_w1": returning / len(w1) if w1 else None,
            "returning_fraction_w2": returning / len(w2) if w2 else None}


def volume_report(w1_rows, w1_manifest, w2_rows, w2_manifest):
    """Build aggregate output from per-account rows for one verified snapshot pair."""
    w1, w2, report = prepare_windows(w1_rows, w1_manifest, w2_rows, w2_manifest)
    report["coverage"] = coverage(w1, w2, len(pair_windows(w1, w2)))
    return report
