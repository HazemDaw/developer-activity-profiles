"""Audit S1.0 aggregate arithmetic from a clone using the Python standard library."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
from statistics import mean, pstdev

ROOT = Path(__file__).resolve().parents[1] / "experiments"
VARIANTS = ("primary", "merge_excluded")


def check(ok, message):
    if not ok:
        raise ValueError(message)


def pair_score(matrix, n):
    """Enumerate pairs of anonymous cell memberships, independently of sklearn."""
    check(len(matrix) == 2 and all(len(row) == 2 for row in matrix)
          and all(type(x) is int and x >= 0 for row in matrix for x in row)
          and sum(map(sum, matrix)) == n, "Invalid binary table")
    if n < 10 or min(*map(sum, matrix), *map(sum, zip(*matrix))) < 2:
        return None
    cells = [(i, j) for i in range(2) for j in range(2) for _ in range(matrix[i][j])]
    together = first = second = 0
    for (a, b), (c, d) in combinations(cells, 2):
        together += a == c and b == d
        first += a == c
        second += b == d
    expected = Fraction(2 * first * second, n * (n - 1))
    return (together - expected) / (Fraction(first + second, 2) - expected)


def validate_score(item, n, field):
    matrix = item.get(field)
    value = pair_score(matrix, n) if matrix is not None else None
    if matrix is not None and field == "transitions":
        check(item["paired_totals"] == {"w1": list(map(sum, matrix)),
                                       "w2": list(map(sum, zip(*matrix)))}, "Incorrect margins")
    if value is None:
        check(item["status"] == "inconclusive" and item["reasons"]
              and "ari" not in item and "exact" not in item, "Invalid gate failure")
    else:
        check(item["status"] == "evaluated" and item["ari"] == float(value), "ARI mismatch")
        if field == "transitions":
            check(item["exact"] == str(value), "Exact score mismatch")
    return value


def validate_temporal(result, reference, n, counts):
    check(result["n"] == n and set(result["methods"]) == set("ABC"), "Wrong population or methods")
    values = {}
    for letter, item in result["methods"].items():
        if letter in "AC":
            key = "volume" if letter == "A" else "kmeans"
            check({k: v for k, v in item.items() if k != "exact"} == reference[key],
                  "Published method differs")
        value = validate_score(item, n, "transitions")
        if value is not None:
            counts[letter] += 1
            values[letter] = value
    expected = {}
    for name in ("B-A", "C-B", "C-A"):
        x, y = name[0], name[-1]
        if x in values and y in values:
            counts[name] += 1
            expected[name] = {"exact": str(values[x] - values[y]),
                              "value": float(values[x]) - float(values[y])}
    check(expected == result["differences"], "Incorrect or ineligible contrast")
    check(expected.get("C-A", {}).get("value") == reference.get("kmeans_minus_volume"),
          "Historical difference changed")
    if len(expected) == 3:
        ba, cb, ca = (expected[k] for k in ("B-A", "C-B", "C-A"))
        check(Fraction(ba["exact"]) + Fraction(cb["exact"]) == Fraction(ca["exact"])
              and abs(ba["value"] + cb["value"] - ca["value"]) <= 1e-12,
              "Contrasts do not reconcile")
        counts["triples"] += 1


def validate_seeds(case, counts):
    item, w1 = case["initialization_B"], case["primary"]["w1"]
    sizes = w1["sizes"]["B"]
    check(item["reference_seed"] == 42 and item["planned"] == 10
          and item["accounts"] == w1["accounts"], "Seed reference mismatch")
    check([r["seed"] for r in item["runs"]] == (list(range(10)) if sizes else []),
          "Wrong seed schedule")
    scores = []
    for run in item["runs"]:
        if "primary_by_seed" in run:
            check(list(map(sum, run["primary_by_seed"])) == sizes, "Wrong reference sizes")
        value = validate_score(run, w1["accounts"], "primary_by_seed")
        if value is not None:
            scores.append(float(value))
    check(item["valid"] == len(scores) and (sizes or item["reasons"]), "Invalid seed count")
    summary = (dict(min=min(scores), max=max(scores), mean=mean(scores), population_sd=pstdev(scores))
               if scores else None)
    check(item.get("ari") == summary, "Seed summary differs")
    counts["seeds"] += len(scores)


def audit():
    def cases(stage):
        return json.loads((ROOT / stage / "results.json").read_bytes())["cases"]

    reference = {**cases("stage6a"), **cases("stage6b4")}
    actual = cases("stage6d")
    check(len(actual) == 6 and reference.keys() == actual.keys(), "Case mismatch")
    counts = Counter()
    for repo, case in actual.items():
        previous = reference[repo]
        common = previous["common_returners"]
        validate_seeds(case, counts)
        for key in ("lost_from_primary", "lost_from_excluded"):
            check(case["common"][key] == common[key], "Attrition differs")
        for variant in VARIANTS:
            item, old = case[variant], previous[variant]
            check(item["coverage"] == old["coverage"] and item["w1_cutoff_A"] == old["w1_cutoff"],
                  "Coverage or threshold mismatch")
            for w in ("w1", "w2"):
                row = item[w]
                check(row["retained"] == old["retained"][w] and row["accounts"] == old[w]["accounts"]
                      and row["single"] == old[w]["one_commit"], "Wrong window totals")
                check(all(s is None or sum(s) == row["accounts"] for s in row["sizes"].values()),
                      "Group size mismatch")
                if any(s and 1 in s for s in row["sizes"].values()):
                    check("B_medians" not in row and (w != "w1" or "B_fit" not in item),
                          "Missing suppression")
            validate_temporal(item["temporal"], old["temporal"], old["coverage"]["returning"], counts)
            validate_temporal(case["common"][variant], common[variant], common["accounts"], counts)
    return dict(counts)


if __name__ == "__main__":
    print("Verified aggregate entries, including repeated populations", audit())
