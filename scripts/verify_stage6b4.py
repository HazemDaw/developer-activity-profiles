"""Audit the sealed Stage 6B.4 outputs offline without fitting or importing a model."""
import argparse
from collections import Counter, defaultdict
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from math import dist, log
from statistics import mean, median, pstdev

from experiments.replication.config import (
    CASES, PROJECT, RECOVERY_CAPTURE, WINDOWS, inventory, private_path, read,
)
from experiments.replication.verify import validate_case
from experiments.stage5b_validate import require
from scripts.verify_stage6b3b import REPORT, audit as check_coverage


RESULTS = PROJECT / "experiments" / "stage6b4" / "results.json"
METHODS = ("volume", "kmeans")
VARIANTS = ("primary", "merge_excluded")
METRICS = ("C", "D", "C/D", "M")


def table(pairs):
    counts = Counter(pairs)
    require(set(counts) <= {(0, 0), (0, 1), (1, 0), (1, 1)}, "Unexpected label")
    return [[counts[i, j] for j in range(2)] for i in range(2)]


def score(matrix, result):
    """Use ordered pair counts and exact integers throughout the adjusted ratio."""
    rows, cols = list(map(sum, matrix)), list(map(sum, zip(*matrix)))
    if "paired_totals" in result:
        require(result["paired_totals"] == {"w1": rows, "w2": cols}, "Wrong paired margins")
    n = sum(rows)
    if n < 10 or min(rows + cols) < 2:
        require(result["status"] == "inconclusive" and result["reasons"] and "ari" not in result,
                "Failed gate must exclude ARI")
        return None

    def pairs(cells):
        return sum(x * (x - 1) for x in cells)

    a, b, joint, total = pairs(rows), pairs(cols), sum(map(pairs, matrix)), n * (n - 1)
    exact = Fraction(2 * (total * joint - a * b), total * (a + b) - 2 * a * b)
    require(result["status"] == "evaluated" and result["ari"] == float(exact), "ARI differs")
    return exact


def temporal(rows, ids, result):
    scores = []
    for method in METHODS:
        matrix = table((rows["w1"][k][method], rows["w2"][k][method]) for k in ids)
        item = result[method]
        require(matrix == item["transitions"] and "paired_totals" in item, "Transition mismatch")
        scores.append(score(matrix, item))
    volume, km = scores
    if None in scores:
        require("kmeans_minus_volume" not in result, "Invalid difference")
        return None
    require(result["kmeans_minus_volume"] == float(km) - float(volume), "Wrong difference")
    return km - volume


def measures(records, exclude):
    by_id = defaultdict(list)
    for row in records:
        if not exclude or row["parent_count"] <= 1:
            by_id[row["author_id"]].append(row)
    result = {}
    for key, commits in by_id.items():
        c = len(commits)
        # Input timestamps were checked as UTC by the coverage verifier.
        d = len({row["committed_at"][:10] for row in commits})
        m = sum(row["parent_count"] > 1 for row in commits)
        result[key] = {"C": c, "D": d, "C/D": c / d, "M": m}
    return result


def vector_check(actual, expected):
    require(all(abs(a - b) <= 1e-10 for a, b in zip(actual, expected, strict=True)),
            "Displayed parameter differs from W1 reconstruction")


def group(rows):
    return {"accounts": len(rows), "medians": {
        field: median(r[field] for r in rows) if rows else None for field in METRICS
    }}


def verify_fit(raw, private, report, exclude, repo_id):
    """Rebuild features and recover centers from the saved W1 partition only."""
    fitted = report["kmeans"]
    require((fitted["n_clusters"], fitted["init"], fitted["n_init"], fitted["random_state"],
             fitted["algorithm"]) == (2, "k-means++", 20, 42, "lloyd"), "Wrong fit settings")
    model = fitted["w1_fit"]
    require(model["log_features"] == ["D", "C/D"] and not model["dropped"], "Unexpected features")
    w1 = measures(raw["w1"], exclude)
    volumes = [r["C"] for r in w1.values()]
    cutoff = min((abs(sum(1 if c <= t else -1 for c in volumes)), t)
                 for t in set(volumes) if t < max(volumes))[1]
    require(cutoff == report["w1_cutoff"], "Cutoff mismatch")
    columns = [[log(r[key]) for r in w1.values()] for key in ("D", "C/D")]
    means, scales = list(map(mean, columns)), list(map(pstdev, columns))
    vector_check(means, model["means"])
    vector_check(scales, model["population_sd"])

    def point(r):
        return [(log(r[key]) - mu) / sd
                for key, mu, sd in zip(("D", "C/D"), means, scales, strict=True)]

    centers = []
    for label in (0, 1):
        members = [point(w1[row["author_id"]]) for row in private["w1"] if row["kmeans"] == label]
        centers.append(tuple(map(mean, zip(*members, strict=True))))
        vector_check(centers[-1], model["standardized_centroids"][label])
    require(centers[0] < centers[1], "Unexpected centroid order")

    rows = {"w1": w1, "w2": measures(raw["w2"], exclude)}
    for w, indexed in rows.items():
        for key, r in indexed.items():
            r.update(repo_id=repo_id, author_id=key, volume=int(r["C"] > cutoff),
                     kmeans=int(dist(point(r), centers[1]) < dist(point(r), centers[0])))
        require([indexed[k] for k in sorted(indexed)] == private[w], "Feature or assignment mismatch")
        values = list(indexed.values())
        summary = report[w]
        require(sum(r["C"] for r in values) == report["retained"][w]
                and sum(r["C"] == cutoff for r in values) == summary["at_cutoff"]
                and sum(r["C"] == 1 for r in values) == summary["one_commit"]
                and len(values) - summary["one_commit"] == summary["repeat_commits"]
                and all(summary[k] == v for k, v in group(values).items()), "Window mismatch")
        require(table((r["volume"], r["kmeans"]) for r in values) == summary["volume_by_kmeans"],
                "Within-window table mismatch")
        for i, label in enumerate(("at_or_below", "above")):
            require(group([r for r in values if r["volume"] == i]) == summary["groups"][label]
                    and group([r for r in values if r["kmeans"] == i]) == summary["kmeans_groups"][i],
                    "Incorrect group summary")
    return rows


def verify_seeds(rows, init):
    n = len(rows)
    reference = Counter(row["kmeans"] for row in rows.values())
    require(init["accounts"] == n and init["reference_seed"] == 42
            and [r["seed"] for r in init["runs"]] == list(range(10)), "Seed schedule mismatch")
    scores = []
    for item in init["runs"]:
        matrix = item["primary_by_seed"]
        require(list(map(sum, matrix)) == [reference[0], reference[1]], "Seed reference mismatch")
        exact = score(matrix, item)
        if exact is not None:
            scores.append(float(exact))
    require(init["valid"] == len(scores), "Wrong seed denominator")
    if scores:
        require(init["ari"] == {"min": min(scores), "max": max(scores), "mean": mean(scores),
                                "population_sd": pstdev(scores)}, "Wrong seed summary")
    else:
        require("ari" not in init, "Empty seed summary must be undefined")


def verify_case(case, raw, private, result):
    assignments, returning, deltas = {}, {}, {}
    for key in VARIANTS:
        item = result[key]
        rows = verify_fit(raw, private[key], item, key == "merge_excluded", case.repo_id)
        left, right = rows["w1"].keys(), rows["w2"].keys()
        ids = left & right
        require(item["coverage"] == {
            "returning": len(ids), "w1_only": len(left - right), "w2_only": len(right - left),
            "returning_fraction_w1": len(ids) / len(left), "returning_fraction_w2": len(ids) / len(right)
        }, "Population mismatch")
        assignments[key], returning[key] = rows, ids
        deltas[key] = temporal(rows, ids, item["temporal"])
    verify_seeds(assignments["primary"]["w1"], result["initialization"])
    common = result["common_returners"]
    ids = set.intersection(*returning.values())
    require(len(ids) == common["accounts"] and len(returning["primary"] - ids) == common["lost_from_primary"]
            and not returning["merge_excluded"] - ids and common["lost_from_excluded"] == 0,
            "Common population mismatch")
    for key in VARIANTS:
        temporal(assignments[key], ids, common[key])
    for method in METHODS:
        for w in WINDOWS:
            matrix = table(tuple(assignments[key][w][k][method] for key in VARIANTS) for k in ids)
            require(matrix == common["primary_by_merge_excluded"][method][w], "Switch table mismatch")
    if all(r["parent_count"] <= 1 for records in raw.values() for r in records):
        require(private["primary"] == private["merge_excluded"]
                and result["primary"] == result["merge_excluded"]
                and common["primary"] == common["merge_excluded"] == result["primary"]["temporal"],
                "Unexpected change without multi-parent commits")
    return deltas["primary"]


def public_copy(report):
    """Suppress both centers because their weighted standardized mean is zero."""
    public = deepcopy(report)
    for result in public["cases"].values():
        for key in VARIANTS:
            item = result[key]
            if any(g["accounts"] == 1 for g in item["w1"]["kmeans_groups"]):
                item["kmeans"]["w1_fit"]["standardized_centroids"] = None
                item["kmeans"]["w1_fit"]["withheld"] = "Singleton and complementary center"
            for w in WINDOWS:
                for g in [*item[w]["kmeans_groups"], *item[w]["groups"].values()]:
                    if g["accounts"] == 1:
                        g.update(medians=None, withheld="Singleton")
    return public


def verify_outputs(names):
    require(len(set(names)) == 2, "Use two fresh replay directories")
    coverage = check_coverage()
    require(coverage == read(REPORT), "Stage 6B.3b coverage differs")
    root = private_path(RECOVERY_CAPTURE)
    capture = read(root / "run.json")
    reference = None
    for name in names:
        out = private_path(name)
        receipt = read(out / "receipt.json")
        require(receipt["exit_code"] == 0 and not receipt["invalid_cases"]
                and receipt["source"]["source_sha256"] == capture["source"]["source_sha256"]
                and receipt["capture_sha256"] == sha256((root / "run.json").read_bytes()).hexdigest()
                and inventory(out) == read(out / "checksums.json"), "Replay provenance mismatch")
        for part in ("first", "second"):
            folder = out / part
            require(sha256((folder / "aggregates.json").read_bytes()).hexdigest()
                    == receipt["aggregate_sha256"], "Aggregate checksum mismatch")
            if reference is None:
                reference = folder
            require(inventory(reference) == inventory(folder)
                    and all(f.read_bytes() == (folder / f.name).read_bytes() for f in reference.iterdir()),
                    "Passes differ")
    report = read(reference / "aggregates.json")
    require(report["synthetic"] is False and report["protocol"] == "E1.0"
            and set(report["cases"]) == {case.repo for case in CASES}, "Wrong study")
    directions = dict.fromkeys(("volume", "kmeans", "ties", "inconclusive"), 0)
    for case in CASES:
        folder = root / case.name
        private = read(reference / f"{case.name}.private.json")
        result = report["cases"][case.repo]
        windows, audits, reasons = validate_case(folder, case, capture["cases"][case.repo])
        require(not reasons and audits == result["audits"], "Unexpected window evidence")
        delta = verify_case(case, windows, private, result)
        direction = ("inconclusive" if delta is None else "kmeans" if delta > 0 else
                     "volume" if delta < 0 else "ties")
        directions[direction] += 1
    require(report["primary_tally"] == dict(directions, planned=4, eligible=4 - directions["inconclusive"]),
            "Wrong directions")
    require(check_coverage() == coverage, "Input changed during verification")
    return public_copy(report)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("outputs", nargs=2, help="Two private E1.0 replay directory names")
    require(verify_outputs(parser.parse_args().outputs) == read(RESULTS), "Public results differ")
    print("All four passes match the verified inputs and privacy-filtered results.")
