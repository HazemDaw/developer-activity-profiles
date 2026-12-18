"""Audit the two archived primary reports offline without fitting any models."""
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from math import dist, isclose, log
from pathlib import Path
from statistics import mean, median, pstdev

from experiments.stage5b_validate import BOUNDS, CASES, read_tip, require, verify_window


ROOT = Path("data/stage5b-v1")
REPORTS = Path("experiments/stage5c")
SOURCE = "6d8a89f836932fc49ebdddcdb4a26ed764a0c08d"
MEASURES = ("C", "D", "C/D", "M")


def measures(records):
    """Rebuild account measures directly from verified retained rows."""
    groups = defaultdict(list)
    for row in records:
        groups[row["repo_id"], row["author_id"]].append(row)
    result = {}
    for key, items in groups.items():
        days = len({datetime.fromisoformat(r["committed_at"]).date() for r in items})
        result[key] = dict(zip(MEASURES, (len(items), days, len(items) / days,
                                          sum(r["parent_count"] > 1 for r in items))))
    return result


def describe(rows):
    return {"accounts": len(rows),
            "medians": {k: median(r[k] for r in rows) if rows else None for k in MEASURES}}


def labels(first, second, report):
    """Exhaustively check the cutoff and assign using the displayed frozen centers."""
    counts = [row["C"] for row in first.values()]
    choices = [(abs(sum(c <= t for c in counts) - sum(c > t for c in counts)), t)
               for t in sorted(set(counts))[:-1]]
    cutoff = min(choices)[1] if choices else None
    require(cutoff == report["w1_cutoff"], "Volume cutoff mismatch")
    methods = {}
    if cutoff is not None:
        methods["volume"] = lambda row: int(row["C"] > cutoff)

    columns = [k for k in ("D", "C/D") if len({r[k] for r in first.values()}) > 1]
    fit = report["kmeans"]["w1_fit"]
    if columns:
        require(fit and fit["log_features"] == columns, "Unexpected W1 transformation")
        vectors = [[log(r[k]) for r in first.values()] for k in columns]
        means, scales = list(map(mean, vectors)), list(map(pstdev, vectors))
        for key, values in (("means", means), ("population_sd", scales)):
            require(all(isclose(x, y, abs_tol=1e-12, rel_tol=0)
                        for x, y in zip(values, fit[key], strict=True)), "W1 scaling mismatch")
        centers = fit["standardized_centroids"]
        require(len(centers) == 2 and centers[0] < centers[1], "Invalid center order")

        def nearest(row):
            point = [(log(row[k]) - m) / s for k, m, s in zip(columns, means, scales)]
            a, b = (dist(point, center) for center in centers)
            # A rounded report alone cannot verify assignments this close to a tie.
            require(abs(a - b) > 3e-12, "Insufficient centroid precision to verify assignment")
            return int(b < a)

        methods["kmeans"] = nearest
    else:
        require(fit is None, "A constant W1 cannot support two clusters")
    assignments = {key: [{account: classify(row) for account, row in table.items()}
                         for table in (first, second)] for key, classify in methods.items()}
    if columns:
        # Check the displayed centroids against their assigned W1 group means.
        groups = assignments["kmeans"][0]
        for group, center in enumerate(centers):
            members = [r for k, r in first.items() if groups[k] == group]
            require(members, "Empty W1 cluster")
            for col, m, s, coordinate in zip(columns, means, scales, center, strict=True):
                actual = mean((log(r[col]) - m) / s for r in members)
                require(isclose(actual, coordinate, rel_tol=0, abs_tol=1e-12), "W1 centroid mismatch")
    return assignments


def matrix(left, right, keys):
    return [[sum(left[k] == i and right[k] == j for k in keys) for j in (0, 1)] for i in (0, 1)]


def check_temporal(left, right, keys, result):
    """Verify assignments first. Only count co-assigned pairs after the frozen gate."""
    transitions = matrix(left, right, keys)
    totals = {"w1": list(map(sum, transitions)), "w2": list(map(sum, zip(*transitions)))}
    require(result["transitions"] == transitions and result["paired_totals"] == totals,
            "Paired transition mismatch")
    if len(keys) < 10 or min(totals["w1"] + totals["w2"]) < 2:
        require(result["status"] == "inconclusive" and "ari" not in result, "Invalid sparse score")
        return None

    pairs = list(combinations(keys, 2))
    a = {pair for pair in pairs if left[pair[0]] == left[pair[1]]}
    b = {pair for pair in pairs if right[pair[0]] == right[pair[1]]}
    expected = Fraction(len(a) * len(b), len(pairs))
    score = (len(a & b) - expected) / (Fraction(len(a) + len(b), 2) - expected)
    require(result["status"] == "evaluated" and float(score) == result["ari"], "ARI mismatch")
    return score


def verify_case(repo):
    name = repo.split("/")[1]
    folder = ROOT / name
    tip = read_tip(folder, repo)
    report = json.loads((REPORTS / f"{name}.json").read_bytes())
    release = json.loads((REPORTS.parent / "stage5b_v1.json").read_bytes())
    case = next(c for c in release["cases"] if c["repo"] == repo)
    require(all(case[k] == v for k, v in tip.items()), "Tip differs from the Stage 5B release")
    require(report["coverage"] == case["accounts"], "Coverage differs from the Stage 5B release")
    hashes = {p.as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in Path("nir_devprofiles").glob("*.py")}
    tables, seen = [], set()
    for i, window in enumerate(("w1", "w2")):
        run = json.loads((folder / f"{window}.run.json").read_bytes())
        require(run["verified_revision"] == SOURCE and run["exit_code"] == 0, "Invalid run record")
        require(hashes == run["source_sha256"], "Source revision mismatch")
        records, _, audit = verify_window(folder / f"{window}.jsonl", tip, BOUNDS[i], BOUNDS[i + 1])
        require(all(case["windows"][window][k] == v for k, v in audit.items()), "Window audit mismatch")
        commits = {r["sha"].lower() for r in records}
        require(seen.isdisjoint(commits), "Commit overlap")
        seen.update(commits)
        tables.append(measures(records))

    first, second = tables
    assignments = labels(first, second, report)
    for key, status in (("volume", report["comparator_status"]), ("kmeans", report["kmeans"]["status"])):
        require(status == ("available" if key in assignments else "unavailable"), "Fit status mismatch")
    paired = first.keys() & second.keys()
    require(report["coverage"]["returning"] == len(paired), "Returning count mismatch")
    for i, table in enumerate(tables):
        window = report[f"w{i+1}"]
        require((window["start_utc"], window["end_utc"]) == BOUNDS[i:i+2], "Report dates differ")
        for key, field in (("volume", "groups"), ("kmeans", "kmeans_groups")):
            require((window[field] is not None) == (key in assignments), "Unexpected group summary")
        tied = sum(r["C"] == report["w1_cutoff"] for r in table.values()) if "volume" in assignments else None
        require(window["at_cutoff"] == tied, "Cutoff count mismatch")
        require(all(window[k] == v for k, v in describe(list(table.values())).items()), "Window summary")
        singles = sum(r["C"] == 1 for r in table.values())
        require(singles == window["one_commit"] and len(table) - singles == window["repeat_commits"],
                "Volume counts differ")
        for key, maps in assignments.items():
            groups = [describe([table[k] for k in table if maps[i][k] == g]) for g in (0, 1)]
            expected = (window["kmeans_groups"] if key == "kmeans" else
                        [window["groups"]["at_or_below"], window["groups"]["above"]])
            require(groups == expected, "Group sizes or medians differ")
        cross = None
        if len(assignments) == 2:
            cross = matrix(assignments["volume"][i], assignments["kmeans"][i], table)
        require(cross == window["volume_by_kmeans"], "Within-window table mismatch")

    temporal = report["temporal"]
    scores = {}
    for key in ("volume", "kmeans"):
        result = temporal[key]
        if key in assignments:
            scores[key] = check_temporal(*assignments[key], paired, result)
        else:
            require(result["status"] == "inconclusive" and "ari" not in result
                    and result["transitions"] is None, "Unavailable method has results")
    if len(scores) == 2 and None not in scores.values():
        delta = scores["kmeans"] - scores["volume"]
        require(isclose(float(delta), temporal["kmeans_minus_volume"], abs_tol=1e-15, rel_tol=0),
                "ARI difference mismatch")
    else:
        require("kmeans_minus_volume" not in temporal, "Invalid ARI difference")
    print(repo, "verified", {k: str(v) for k, v in scores.items() if v is not None} or "no eligible ARI")


if __name__ == "__main__":
    for case in CASES:
        verify_case(case)
