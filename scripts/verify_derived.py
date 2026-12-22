"""Custodian-only feasibility check. No row, key, model or mapping is written."""
import argparse
from secrets import token_hex

from experiments.replication.analysis import verified_agreement
from experiments.replication.config import PROJECT, read
from experiments.stage5b_validate import require
from experiments.stage6a.sensitivity import Run, WINDOWS, initialization
from nir_devprofiles.stability import _describe, fit_kmeans
from nir_devprofiles.volume import coverage, fit_volume_cutoff
from scripts.component_comparison import (
    VARIANTS, b_initialization, compare, describe, fit_log_volume, supplement,
)
from scripts.reconstruction_checks import MANIFEST, check_sources, retained_signature
from scripts.stage6d import reproduce, validated_inputs, verify_inputs
from scripts.verify_stage6b4 import measures, table


def derive(windows):
    """Lists convey numeric row order. A fresh key links records only inside this case."""
    keys = {}
    candidate = {}
    for w in WINDOWS:
        full = measures(windows[w], False)
        filtered = measures(windows[w], True)
        candidate[w] = []
        for author in sorted(full):
            if author not in keys:
                keys[author] = token_hex(16)
            row = full[author]
            candidate[w].append((keys[author], row["C"], row["D"], row["M"],
                                 filtered.get(author, {}).get("D", 0)))
    require(len(set(keys.values())) == len(keys), "Key collision")
    return candidate


def restore(candidate, filtered):
    """Reconstruct only the measures used by the frozen rules, in saved order."""
    tables = {}
    for w in WINDOWS:
        rows = tables[w] = {}
        seen = set()
        for key, c, d, m, remaining_days in candidate[w]:
            require(key not in seen and all(type(x) is int for x in (c, d, m, remaining_days))
                    and 1 <= d <= c and 0 <= m <= c and 0 <= remaining_days <= min(d, c - m)
                    and (remaining_days == 0) == (c == m) and d - remaining_days <= m,
                    "Invalid candidate record")
            seen.add(key)
            if filtered:
                c, d, m = c - m, remaining_days, 0
                if not c:
                    continue
            rows[key] = {"C": c, "D": d, "C/D": c / d, "M": m}
    return tables


def fit_candidate(candidate, filtered):
    """All methods fit the original full W1 order. Pseudonyms never enter a fit."""
    rows = restore(candidate, filtered)
    first = list(rows["w1"].values())
    cutoff = fit_volume_cutoff(first)
    model, reason = fit_kmeans(first)
    control, control_reason = fit_log_volume(first)
    for window in rows.values():
        values = list(window.values())
        _describe(values, model, cutoff)
        if control is not None:
            for r, label in zip(values, control.predict(values), strict=True):
                r["log_volume"] = label
    failures = {"volume": "Fewer than two distinct W1 counts" if cutoff is None else None,
                "kmeans": reason, "log_volume": control_reason}
    run = Run(rows, model, failures, {"w1_cutoff": cutoff}, verified_agreement)
    run.report["coverage"] = coverage(rows["w1"], rows["w2"], len(run.returning))
    return run, control


def verify_candidate(candidate, original, expected):
    runs = {}
    for k in VARIANTS:
        run, control = fit_candidate(candidate, k == "merge_excluded")
        runs[k] = run
        ref = original[k]
        require(run.model == ref.model and run.failures == ref.failures, "Frozen fit mismatch")
        for w in WINDOWS:
            require(list(run.tables[w].values()) == [
                {f: v for f, v in r.items() if f not in ("repo_id", "author_id")}
                for r in ref.tables[w].values()], "Measure, ordering or label mismatch")
        result = {**describe(run, control), "temporal": compare(run, run.returning)}
        require(result == expected[k], "Variant disagrees with S1.0")
        if k == "primary":
            require(b_initialization(run, control) == expected["initialization_B"]
                    and initialization(run) == initialization(ref), "Seed sensitivity differs")
    left, right = (runs[k] for k in VARIANTS)
    common = sorted(left.returning & right.returning)
    target = expected["common"]
    for k, run in runs.items():
        require(compare(run, common) == target[k], "Common result differs")
    require(len(left.returning) - len(common) == target["lost_from_primary"] and
            len(right.returning) - len(common) == target["lost_from_excluded"], "Wrong attrition")
    for letter, key in (("A", "volume"), ("B", "log_volume"), ("C", "kmeans")):
        changes = None
        if not (left.failures[key] or right.failures[key]):
            changes = {w: table(zip(left.labels(w, key, common), right.labels(w, key, common),
                                    strict=True)) for w in WINDOWS}
        require(changes == target["primary_by_merge_excluded"][letter], "Reassignment differs")


def validate():
    check_sources()
    before = verify_inputs()
    try:
        inputs = validated_inputs()
        require(retained_signature({k: v[1] for k, v in inputs.items()}) ==
                read(MANIFEST)["retained_signature"], "Original retained evidence differs")
        references = reproduce(inputs)
        published = read(PROJECT / "experiments/stage6d/results.json")["cases"]
        for repo, runs in references.items():
            windows = inputs[repo][1]
            require(supplement(runs, windows) == published[repo], "Original supplement differs")
            verify_candidate(derive(windows), runs, published[repo])
        require(len(references) == 6, "Missing case")
    finally:
        require(verify_inputs() == before, "Archive integrity changed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--private-validation", required=True, action="store_true")
    parser.parse_args()
    validate()
    print("All six private in-memory checks matched. No derived rows persisted.")
