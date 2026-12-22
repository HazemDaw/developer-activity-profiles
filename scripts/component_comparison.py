"""S1.0. Compare three frozen assignment rules within one verified case."""
from math import isclose, log
from statistics import mean, pstdev

import numpy as np
from sklearn.cluster import KMeans
from threadpoolctl import threadpool_limits

from experiments.replication.analysis import verified_agreement
from experiments.stage5b_validate import require
from experiments.stage6a.sensitivity import (
    Run, WINDOWS, common_returners, fit_run, initialization,
)
from nir_devprofiles.stability import FrozenKMeans, OPTIONS
from nir_devprofiles.volume import group_summary
from scripts.verify_stage6b4 import VARIANTS, measures, score, table, verify_seeds

METHODS = {"A": "volume", "B": "log_volume", "C": "kmeans"}
CONTRASTS = (("B", "A"), ("C", "B"), ("C", "A"))


def fit_log_volume(rows):
    """Fit B in the original numeric W1 order, without W2 or returner inputs."""
    if len(rows) < 2:
        return None, "W1 has fewer than two accounts"
    x = np.log(np.array([r["C"] for r in rows], dtype=float))
    if np.all(x == x[0]):
        return None, "Log commit count is constant in W1"
    mu, sigma = float(x.mean()), float(x.std(ddof=0))
    z = ((x - mu) / sigma).reshape(-1, 1)
    if len(np.unique(z)) < 2:
        return None, "Fewer than two distinct standardized W1 vectors"
    with threadpool_limits(limits=1):
        fit = KMeans(**OPTIONS).fit(z)
    centers = tuple(sorted(map(tuple, fit.cluster_centers_.tolist())))
    if (len(set(centers)) != 2 or not np.isfinite(centers).all()
            or len(set(fit.labels_)) != 2):
        return None, "K-Means returned degenerate W1 groups or centroids"
    model = FrozenKMeans(("C",), (mu,), (sigma,), centers)
    if len(set(model.predict(rows))) != 2:
        return None, "Frozen W1 assignments collapsed to a single group"
    return model, None


def original_runs(repo_id, windows):
    """Recreate the entire original analysis before introducing B."""
    runs = {variant: fit_run(repo_id, windows, exclude_merges=variant == "merge_excluded",
                            agreement=verified_agreement) for variant in VARIANTS}
    report = {"initialization": initialization(runs["primary"]),
              "common_returners": common_returners(*runs.values())}
    for variant, run in runs.items():
        report[variant] = {**run.report, "retained": {
            w: sum(row["C"] for row in run.tables[w].values()) for w in WINDOWS}}
    return runs, report


def add_log_volume(run, windows, filtered):
    """Attach B to the same full tables. Independently check inputs and predictions."""
    w1 = list(run.tables["w1"].values())
    model, reason = fit_log_volume(w1)
    run.failures["log_volume"] = reason
    for w in WINDOWS:
        values = list(run.tables[w].values())
        rebuilt = measures(windows[w], filtered)
        require([r["author_id"] for r in values] == sorted(rebuilt) and all(
            all(r[k] == v for k, v in rebuilt[r["author_id"]].items()) for r in values
        ), "Feature or row-order mismatch")
        if model:
            for r, label in zip(values, model.predict(values), strict=True):
                r["log_volume"] = label
    if not model:
        return None

    # Separate scalar reconstruction using only W1 groups and the raw counts.
    logs = [log(r["C"]) for r in w1]
    mu, sd = mean(logs), pstdev(logs)
    centers = [mean(x for x, r in zip(logs, w1) if r["log_volume"] == g) for g in (0, 1)]
    require(abs(mu - model.means[0]) <= 1e-10 and abs(sd - model.scales[0]) <= 1e-10
            and centers[0] < centers[1] and all(
                abs((x - mu) / sd - center[0]) <= 1e-10
                for x, center in zip(centers, model.centroids, strict=True)), "B fit mismatch")
    for rows in run.tables.values():
        for r in rows.values():
            x = log(r["C"])
            require(r["log_volume"] == int(abs(x - centers[1]) < abs(x - centers[0])),
                    "B assignment mismatch")
    return model


def b_initialization(run, model):
    # Reuse the frozen seed routine with an isolated W1-only view of method B.
    view = {key: {"C": r["C"], "kmeans": r.get("log_volume")}
            for key, r in run.tables["w1"].items()}
    reference = Run({"w1": view}, model, {"kmeans": run.failures["log_volume"]},
                    {}, verified_agreement)
    result = initialization(reference)
    if model and all("primary_by_seed" in entry for entry in result["runs"]):
        verify_seeds(view, result)
    else:
        for entry in result["runs"]:
            if "primary_by_seed" in entry:
                score(entry["primary_by_seed"], entry)
            else:
                require("ari" not in entry and entry["reasons"], "Invalid seed failure")
    return result


def compare(run, population):
    """Gate each method independently and use the exact same keys for all three."""
    keys = sorted(population)
    require(set(keys) <= run.returning, "Pair outside returning population")
    scores, exact = {}, {}
    for letter, method in METHODS.items():
        failure = run.failures[method]
        if failure:
            scores[letter] = {"status": "inconclusive", "reasons": [failure], "transitions": None}
            continue
        a, b = (run.labels(w, method, keys) for w in WINDOWS)
        item = verified_agreement(a, b)
        value = score(table(zip(a, b, strict=True)), item)
        if value is not None:
            exact[letter] = value
            item["exact"] = str(value)
        scores[letter] = item

    # B must not change the original assignments or their evaluation on these keys.
    reference = run.evaluate(keys)
    for letter in ("A", "C"):
        observed = {k: v for k, v in scores[letter].items() if k != "exact"}
        require(observed == reference[METHODS[letter]], "Original temporal comparison changed")
    differences = {}
    for left, right in CONTRASTS:
        if left in exact and right in exact:
            value = scores[left]["ari"] - scores[right]["ari"]
            fraction = exact[left] - exact[right]
            require(isclose(value, float(fraction), abs_tol=1e-12, rel_tol=0), "Difference mismatch")
            differences[f"{left}-{right}"] = {"value": value, "exact": str(fraction)}
    if len(exact) == 3:
        ba, cb, ca = (differences[k]["value"] for k in ("B-A", "C-B", "C-A"))
        a, b, c = (exact[k] for k in "ABC")
        require((b - a) + (c - b) == c - a
                and isclose(ba + cb, ca, abs_tol=1e-12, rel_tol=0), "Contrasts do not reconcile")
    require(differences.get("C-A", {}).get("value") == reference.get("kmeans_minus_volume"),
            "Original difference changed")
    return {"n": len(keys), "methods": scores, "differences": differences}


def describe(run, model):
    """Allowlist aggregates only. Withhold complementary values for sparse fits."""
    result = {"w1_cutoff_A": run.report["w1_cutoff"], "coverage": run.report["coverage"]}
    for w, indexed in run.tables.items():
        rows = list(indexed.values())
        sizes = {}
        for letter, key in METHODS.items():
            sizes[letter] = None if run.failures[key] else [
                sum(r[key] == i for r in rows) for i in (0, 1)]
        result[w] = {"accounts": len(rows), "retained": sum(r["C"] for r in rows),
                     "single": sum(r["C"] == 1 for r in rows), "sizes": sizes}
        if model and not any(g and 1 in g for g in sizes.values()):
            result[w]["B_medians"] = [
                group_summary([r for r in rows if r["log_volume"] == i])["medians"]
                for i in (0, 1)]
    if model and "B_medians" in result["w1"]:
        result["B_fit"] = {"mean_ln_C": model.means[0], "population_sd": model.scales[0],
                           "centers": [x[0] for x in model.centroids]}
    return result


def supplement(runs, windows):
    """Use once after original-result validation. Never export keyed tables."""
    models = {k: add_log_volume(run, windows, k == "merge_excluded") for k, run in runs.items()}
    original, excluded = (runs[k] for k in VARIANTS)
    common = sorted(original.returning & excluded.returning)
    require(set(common) == excluded.returning, "Filtering created returners")
    result = {"initialization_B": b_initialization(original, models["primary"])}
    for k, run in runs.items():
        result[k] = {**describe(run, models[k]), "temporal": compare(run, run.returning)}
    paired = {k: compare(run, common) for k, run in runs.items()}
    changes = {}
    for letter, method in METHODS.items():
        changes[letter] = None
        if not original.failures[method] and not excluded.failures[method]:
            changes[letter] = {
                w: table(zip(original.labels(w, method, common),
                             excluded.labels(w, method, common), strict=True)) for w in WINDOWS}
    result["common"] = {**paired, "lost_from_primary": len(original.returning) - len(common),
                        "lost_from_excluded": len(excluded.returning) - len(common),
                        "primary_by_merge_excluded": changes}
    if all(r["parent_count"] <= 1 for records in windows.values() for r in records):
        require(original.tables == excluded.tables and result["primary"] == result["merge_excluded"],
                "Unexpected effect without multi-parent commits")
    return result
