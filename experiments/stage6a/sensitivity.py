"""Protocol v1.0 sensitivities for one pair of verified repository windows."""
from dataclasses import dataclass, replace
from statistics import mean, pstdev
from typing import Callable

import numpy as np
import sklearn
from sklearn.cluster import KMeans
from threadpoolctl import threadpool_limits

from experiments.stage5b_validate import BOUNDS, require
from experiments.stage5c_verify import check_temporal
from nir_devprofiles.features import build_developer_features
from nir_devprofiles.github_api import utc_instant
from nir_devprofiles.stability import (
    MIN_GROUP, MIN_RETURNING, OPTIONS, FrozenKMeans, _describe, _logs, _table,
    fit_kmeans, temporal_agreement,
)
from nir_devprofiles.volume import account_measures, coverage, fit_volume_cutoff, window_summary


METHODS = ("volume", "kmeans")
WINDOWS = ("w1", "w2")


def checked_agreement(left, right):
    """Apply the original gates, then independently verify with exact pair counts."""
    result = temporal_agreement(left, right)
    check_temporal(dict(enumerate(left)), dict(enumerate(right)), range(len(left)), result)
    return result


@dataclass
class Run:
    """Keep full-precision fit and keyed rows private, separate from the public report."""
    tables: dict
    model: FrozenKMeans | None
    failures: dict
    report: dict
    agreement: Callable = checked_agreement

    @property
    def returning(self):
        return self.tables["w1"].keys() & self.tables["w2"].keys()

    def labels(self, window, method, keys):
        return [self.tables[window][key][method] for key in keys]

    def evaluate(self, keys):
        """Only select already classified rows. Apply each method's gates afresh."""
        keys = sorted(keys)
        results = {}
        for method in METHODS:
            if self.failures[method]:
                results[method] = {"status": "inconclusive", "transitions": None,
                                   "reasons": [self.failures[method]]}
            else:
                results[method] = self.agreement(
                    self.labels("w1", method, keys), self.labels("w2", method, keys))
        if all("ari" in results[m] for m in METHODS):
            results["kmeans_minus_volume"] = results["kmeans"]["ari"] - results["volume"]["ari"]
        return results


def fit_run(repo_id, windows, *, exclude_merges, agreement=checked_agreement):
    """Filter commits before rebuilding C, D, C/D and M. Never edit a source manifest."""
    def measures(window):
        records = [r for r in windows[window] if not exclude_merges or r["parent_count"] <= 1]
        features, _ = build_developer_features(records)
        return account_measures(features, repo_id, len(records))

    w1 = measures("w1")
    cutoff = fit_volume_cutoff(w1)
    model, reason = fit_kmeans(w1)
    tables, summaries = {}, {}
    for i, (window, rows) in enumerate((("w1", w1), ("w2", measures("w2")))):
        summaries[window] = {
            **window_summary(rows, cutoff, utc_instant(BOUNDS[i]), utc_instant(BOUNDS[i + 1])),
            **_describe(rows, model, cutoff),
        }
        tables[window] = {(r["repo_id"], r["author_id"]): r for r in rows}

    failures = {"volume": "Fewer than two distinct W1 counts" if cutoff is None else None,
                "kmeans": reason}
    run = Run(tables, model, failures, {
        **summaries,
        "w1_cutoff": cutoff,
        "comparator_status": "available" if cutoff is not None else "unavailable",
        "kmeans": {**OPTIONS, "sklearn": sklearn.__version__,
                   "status": "available" if model else "unavailable",
                   "w1_fit": model.summary() if model else None},
        "ari_gate": {"min_returning": MIN_RETURNING, "min_per_group_per_window": MIN_GROUP},
    }, agreement)
    run.report["coverage"] = coverage(tables["w1"], tables["w2"], len(run.returning))
    run.report["temporal"] = run.evaluate(run.returning)
    return run


def seed_comparison(rows, primary, x, seed, agreement=checked_agreement):
    """Reuse the seed-42 W1 scaling. Only the random state changes."""
    with threadpool_limits(limits=1):
        fit = KMeans(**{**OPTIONS, "random_state": seed}).fit(x)
    centers = tuple(sorted(map(tuple, fit.cluster_centers_.tolist())))
    if len(set(centers)) != 2 or not np.isfinite(centers).all() or len(set(fit.labels_)) != 2:
        return {"seed": seed, "status": "inconclusive",
                "reasons": ["K-Means returned degenerate W1 groups or centroids"]}
    labels = replace(primary, centroids=centers).predict(rows)
    result = agreement([row["kmeans"] for row in rows], labels)
    # These are two W1 partitions. Never describe them as successive windows.
    entry = {"seed": seed, "status": result["status"], "primary_by_seed": result["transitions"]}
    if "ari" in result:
        entry["ari"] = result["ari"]
    else:
        reasons = []
        if len(rows) < MIN_RETURNING:
            reasons.append(f"{len(rows)} W1 accounts, minimum {MIN_RETURNING}")
        for side, label in (("w1", "Reference"), ("w2", "Refit")):
            for group, n in enumerate(result["paired_totals"][side]):
                if n < MIN_GROUP:
                    reasons.append(f"{label} group {group} has {n} W1 accounts, minimum {MIN_GROUP}")
        entry["reasons"] = reasons or result["reasons"]
    return entry


def initialization(run):
    rows = list(run.tables["w1"].values())
    report = {"reference_seed": OPTIONS["random_state"], "accounts": len(rows),
              "planned": 10, "valid": 0, "runs": []}
    if run.model is None:
        return {**report, "status": "inconclusive", "reasons": [run.failures["kmeans"]]}
    x = (_logs(rows, run.model.columns) - run.model.means) / run.model.scales
    runs = [seed_comparison(rows, run.model, x, seed, run.agreement) for seed in range(10)]
    scores = [entry["ari"] for entry in runs if "ari" in entry]
    report.update(runs=runs, valid=len(scores), status="evaluated" if scores else "inconclusive")
    if scores:
        report["ari"] = {"min": min(scores), "max": max(scores),
                         "mean": mean(scores), "population_sd": pstdev(scores)}
    return report


def common_returners(primary, excluded):
    common = primary.returning & excluded.returning
    require(common == excluded.returning, "Exclusion cannot create returners")
    # Rows are primary labels and columns are re-fitted labels in the SAME window.
    switches = {}
    keys = sorted(common)
    for method in METHODS:
        if primary.failures[method] or excluded.failures[method]:
            switches[method] = None
        else:
            switches[method] = {
                w: _table(primary.labels(w, method, keys), excluded.labels(w, method, keys))
                for w in WINDOWS
            }
    return {
        "accounts": len(common),
        "lost_from_primary": len(primary.returning - common),
        "lost_from_excluded": len(excluded.returning - common),
        "primary": primary.evaluate(common),
        "merge_excluded": excluded.evaluate(common),
        "primary_by_merge_excluded": switches,
    }


def analyze(repo_id, windows, expected=None):
    """Only call with verified study snapshots or independent synthetic fixtures."""
    primary = fit_run(repo_id, windows, exclude_merges=False)
    if expected is not None:
        require({**primary.report, "data_kind": "collected"} == expected,
                "Seed-42 replay differs from Stage 5C")
    seeds = initialization(primary)
    excluded = fit_run(repo_id, windows, exclude_merges=True)
    for run in (primary, excluded):
        run.report["retained"] = {
            w: sum(row["C"] for row in run.tables[w].values()) for w in WINDOWS
        }
    return {"primary": primary.report, "initialization": seeds,
            "merge_excluded": excluded.report, "common_returners": common_returners(primary, excluded)}
