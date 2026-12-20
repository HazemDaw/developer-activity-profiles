"""E1.0 offline analysis with an independent, constant-space ARI audit."""
from fractions import Fraction
from math import comb

from experiments.stage5b_validate import require
from experiments.stage6a.sensitivity import Run, common_returners, fit_run, initialization
from nir_devprofiles.features import build_developer_features
from nir_devprofiles.github_api import utc_instant
from nir_devprofiles.stability import _describe, fit_kmeans, temporal_agreement
from nir_devprofiles.volume import account_measures, fit_volume_cutoff, window_summary

from .config import WINDOWS


def exact_ari(table):
    """ARI from a binary contingency table. Never score a failed paired margin."""
    require(len(table) == 2 and all(len(row) == 2 for row in table)
            and all(type(n) is int and n >= 0 for row in table for n in row), "Invalid counts")
    rows = list(map(sum, table))
    cols = list(map(sum, zip(*table)))
    n = sum(rows)
    if n < 10 or min(rows + cols) < 2:
        return None
    same = sum(comb(value, 2) for row in table for value in row)
    a, b = (sum(comb(value, 2) for value in sizes) for sizes in (rows, cols))
    expected = Fraction(a * b, comb(n, 2))
    denominator = Fraction(a + b, 2) - expected
    return (same - expected) / denominator if denominator else None


def verified_agreement(left, right):
    table = [[0, 0], [0, 0]]
    for a, b in zip(left, right, strict=True):
        require(a in (0, 1) and b in (0, 1), "Invalid group")
        table[a][b] += 1
    score = exact_ari(table)
    result = temporal_agreement(left, right)
    require(result["transitions"] == table and result["paired_totals"] == {
        "w1": list(map(sum, table)), "w2": list(map(sum, zip(*table)))}, "Transition mismatch")
    if score is None:
        require("ari" not in result and result["status"] == "inconclusive", "Invalid sparse ARI")
    else:
        require(result["status"] == "evaluated" and result["ari"] == float(score), "ARI mismatch")
    return result


def compare(case, windows):
    """Accept two independently verified windows. Emit keyed audit rows only to private storage."""
    primary, excluded = [
        fit_run(case.repo_id, windows, exclude_merges=flag, agreement=verified_agreement)
        for flag in (False, True)
    ]
    report = {"initialization": initialization(primary),
              "common_returners": common_returners(primary, excluded)}
    private = {}
    for key, run in (("primary", primary), ("merge_excluded", excluded)):
        report[key] = run.report
        report[key]["retained"] = {
            w: sum(row["C"] for row in run.tables[w].values()) for w in WINDOWS
        }
        private[key] = {w: list(run.tables[w].values()) for w in WINDOWS}
    return report, private


def partial(case, windows):
    """Retain independently verified descriptions and W1 seed checks without inventing W2."""
    report, private = {}, {}
    for window, records in windows.items():
        features, _ = build_developer_features(records)
        rows = account_measures(features, case.repo_id, len(records))
        cutoff = fit_volume_cutoff(rows) if window == "w1" else None
        report[window] = window_summary(rows, cutoff, *map(utc_instant, WINDOWS[window]))
        private[window] = rows
        if window == "w1":
            model, reason = fit_kmeans(rows)
            report["w1_cutoff"] = cutoff
            report["w1_fit"] = model.summary() if model else None
            report[window].update(_describe(rows, model, cutoff))
            indexed = {(case.repo_id, row["author_id"]): row for row in rows}
            run = Run({"w1": indexed}, model, {"kmeans": reason}, {}, verified_agreement)
            report["initialization"] = initialization(run)
    return report, private


def tally(cases):
    counts = {"kmeans": 0, "volume": 0, "ties": 0, "inconclusive": 0}
    for report in cases.values():
        temporal = report.get("primary", {}).get("temporal", {})
        if "kmeans_minus_volume" not in temporal:
            counts["inconclusive"] += 1
            continue
        a, b = (exact_ari(temporal[m]["transitions"]) for m in ("kmeans", "volume"))
        require(a is not None and b is not None
                and temporal["kmeans_minus_volume"] == float(a) - float(b), "Invalid comparison")
        counts["kmeans" if a > b else "volume" if b > a else "ties"] += 1
    return {**counts, "eligible": len(cases) - counts["inconclusive"], "planned": len(cases)}
