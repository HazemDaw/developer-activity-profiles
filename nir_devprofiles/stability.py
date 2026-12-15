"""Fit two activity groups in W1 and measure agreement on paired accounts."""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite

import numpy as np
import sklearn
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
from threadpoolctl import threadpool_limits

from .features import pair_windows
from .volume import coverage, group_summary, prepare_windows

FEATURES = ("D", "C/D")
OPTIONS = dict(n_clusters=2, init="k-means++", n_init=20, random_state=42, algorithm="lloyd")
MIN_RETURNING = 10
MIN_GROUP = 2


def _logs(rows, columns):
    values = np.array([[row[key] for key in columns] for row in rows], dtype=float)
    return np.log(values.reshape(len(rows), len(columns)))


@dataclass(frozen=True)
class FrozenKMeans:
    columns: tuple[str, ...]
    means: tuple[float, ...]
    scales: tuple[float, ...]
    centroids: tuple[tuple[float, ...], ...]

    def predict(self, rows):
        x = (_logs(rows, self.columns) - self.means) / self.scales
        distances = ((x[:, None, :] - self.centroids) ** 2).sum(axis=2)
        # Column order is the W1 centroid order. An exact tie goes to group 0.
        return distances.argmin(axis=1).tolist()

    def summary(self):
        # Round for portable JSON display only. Predictions use full precision.
        def display(values):
            return [round(x, 12) + 0.0 for x in values]  # Normalize negative zero.

        return {
            "log_features": list(self.columns),
            "dropped": [key for key in FEATURES if key not in self.columns],
            "means": display(self.means), "population_sd": display(self.scales),
            "standardized_centroids": [display(center) for center in self.centroids],
        }


def fit_kmeans(w1):
    """Return a frozen fit and no error, or a specific unavailability reason."""
    if len(w1) < 2:
        return None, "W1 has fewer than two accounts"
    logs = _logs(w1, FEATURES)
    # Detect exact constants before computing the SD to avoid roundoff artifacts.
    keep = np.any(logs != logs[0], axis=0)
    if not keep.any():
        return None, "Both log features are constant in W1"
    columns = tuple(key for key, varies in zip(FEATURES, keep) if varies)
    logs = logs[:, keep]
    means, scales = logs.mean(axis=0), logs.std(axis=0, ddof=0)
    x = (logs - means) / scales
    if len(np.unique(x, axis=0)) < 2:
        return None, "Fewer than two distinct standardized W1 vectors"

    with threadpool_limits(limits=1):
        fit = KMeans(**OPTIONS).fit(x)
    centers = tuple(sorted(tuple(row) for row in fit.cluster_centers_.tolist()))
    if (len(set(centers)) != 2 or not np.isfinite(centers).all()
            or len(set(fit.labels_)) != 2):
        return None, "K-Means returned degenerate W1 groups or centroids"
    model = FrozenKMeans(columns, tuple(means.tolist()), tuple(scales.tolist()), centers)
    if len(set(model.predict(w1))) != 2:
        return None, "Frozen W1 assignments collapsed to a single group"
    return model, None


def _table(left, right):
    counts = [[0, 0], [0, 0]]
    for a, b in zip(left, right, strict=True):
        counts[a][b] += 1
    return counts


def temporal_agreement(first, second):
    """Evaluate two aligned binary label vectors from a verified, fitted pair."""
    counts = _table(first, second)
    totals = {"w1": list(map(sum, counts)), "w2": list(map(sum, zip(*counts)))}
    result = {"transitions": counts, "paired_totals": totals, "status": "inconclusive"}
    reasons = []
    if len(first) < MIN_RETURNING:
        reasons.append(f"{len(first)} returning accounts, minimum {MIN_RETURNING}")
    for window, sizes in totals.items():
        for group, n in enumerate(sizes):
            if n < MIN_GROUP:
                reasons.append(f"{window} group {group} has {n} returners, minimum {MIN_GROUP}")
    if reasons:
        return {**result, "reasons": reasons}
    score = float(adjusted_rand_score(first, second))
    if not isfinite(score):
        return {**result, "reasons": ["Adjusted Rand index is undefined"]}
    return {**result, "status": "evaluated", "ari": score}


def _describe(rows, model, cutoff):
    if cutoff is not None:
        for row in rows:
            row["volume"] = int(row["C"] > cutoff)
    if model is None:
        return {"kmeans_groups": None, "volume_by_kmeans": None}
    labels = model.predict(rows)
    for row, label in zip(rows, labels, strict=True):
        row["kmeans"] = label
    return {
        "kmeans_groups": [group_summary([row for row in rows if row["kmeans"] == i]) for i in (0, 1)],
        "volume_by_kmeans": _table([row["volume"] for row in rows], labels) if cutoff is not None else None,
    }


def stability_report(w1_rows, w1_manifest, w2_rows, w2_manifest):
    """Compare both methods on one shared set of numeric repository/account pairs."""
    w1, w2, volume = prepare_windows(w1_rows, w1_manifest, w2_rows, w2_manifest)
    cutoff = volume["w1_cutoff"]
    model, reason = fit_kmeans(w1)
    # Only the fresh account measures carry labels. Never export identifiers.
    report = {
        "data_kind": volume["data_kind"],
        "w1_cutoff": cutoff, "comparator_status": volume["comparator_status"],
        "kmeans": {"sklearn": sklearn.__version__, **OPTIONS,
                   "status": "available" if model else "unavailable",
                   "w1_fit": model.summary() if model else None},
        "ari_gate": {"min_returning": MIN_RETURNING, "min_per_group_per_window": MIN_GROUP},
        "w1": {**volume["w1"], **_describe(w1, model, cutoff)},
        "w2": {**volume["w2"], **_describe(w2, model, cutoff)},
    }
    pairs = pair_windows(w1, w2)
    report["coverage"] = coverage(w1, w2, len(pairs))
    temporal = {}
    for key, failure in (("volume", "Fewer than two distinct W1 counts" if cutoff is None else None),
                         ("kmeans", reason)):
        if failure:
            temporal[key] = {"status": "inconclusive", "reasons": [failure], "transitions": None}
        else:
            temporal[key] = temporal_agreement([a[key] for a, _ in pairs], [b[key] for _, b in pairs])
    if "ari" in temporal["kmeans"] and "ari" in temporal["volume"]:
        temporal["kmeans_minus_volume"] = temporal["kmeans"]["ari"] - temporal["volume"]["ari"]
    report["temporal"] = temporal
    return report
