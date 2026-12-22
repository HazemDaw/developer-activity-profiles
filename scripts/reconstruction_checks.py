"""Public reconstruction anchors and read-only review of the analytical source."""
from hashlib import sha256
from pathlib import Path
from statistics import mean, pstdev

from experiments.replication.analysis import tally
from experiments.replication.config import PROJECT, encode, provenance, read
from experiments.stage5b_validate import require
from scripts.stage6d import text_digest
from scripts.verify_stage6d import audit, validate_score

MANIFEST = PROJECT / "scripts/reconstruction.json"
SOURCES = ("docs/empirical_study_design.md", "docs/extended_empirical_study_design.md",
           "docs/replication_recovery_r1.md", "docs/supplementary_component_protocol.md",
           "scripts/verify_stage6b3b.py", "scripts/verify_stage6b4.py",
           "scripts/component_comparison.py", "scripts/stage6d.py", "scripts/verify_stage6d.py")
REFERENCE = ("stage5b_v1.json", "stage5c/coverage.json", "stage5c/flask.json", "stage5c/pytest.json",
             "stage6a/results.json", "stage6b3b/coverage.json", "stage6b4/results.json",
             "stage6d/results.json")


def fingerprint(mapping):
    return sha256(encode(mapping)).hexdigest()


def fingerprints(source):
    files = source["source_sha256"]
    return {
        "original_package": fingerprint({k: v for k, v in files.items() if k.startswith("nir_devprofiles/")}),
        "recovery_sources": fingerprint(files),
        "protocols_and_analysis": fingerprint({k: text_digest(PROJECT / k) for k in SOURCES}),
        "published_references": fingerprint({k: text_digest(PROJECT / "experiments" / k)
                                              for k in REFERENCE}),
    }


def check_sources():
    require(Path.cwd().resolve() == PROJECT, "Run from the root of the Git checkout")
    source = provenance(["python", "-m", "scripts.reconstruct"])
    manifest = read(MANIFEST)
    require(fingerprint(manifest) == "442e57f3bc57e4cbdd233b779a41d20840277d722129bd41b0955cb4dc12d388",
            "Reconstruction manifest differs")
    require(fingerprints(source) == manifest["fingerprints"],
            "Frozen sources, protocols or reference files differ")
    return source


def retained_signature(windows_by_repo):
    """One joint checksum. Omit IDs but bind membership, order, matching and commit selection."""
    material = {}
    for repo, windows in windows_by_repo.items():
        ids = sorted({row["author_id"] for rows in windows.values() for row in rows})
        order = {key: i for i, key in enumerate(ids)}
        material[repo] = {
            w: sorted((r["sha"], order[r["author_id"]], r["committed_at"], r["parent_count"],
                       r["authored_at"], r["author_type"]) for r in rows)
            for w, rows in windows.items()
        }
    return fingerprint(material)


def published_checks():
    """Audit the original seed tables as well as the supplementary arithmetic."""
    root = PROJECT / "experiments"
    initial = read(root / "stage6a/results.json")["cases"]
    extension = read(root / "stage6b4/results.json")
    require(tally(extension["cases"]) == extension["primary_tally"], "Replication tally differs")
    for repo, item in initial.items():
        published = read(root / "stage5c" / (repo.split("/")[1] + ".json"))
        primary = dict(item["primary"], data_kind="collected")
        primary.pop("retained")
        require(published == primary, "Stage 5C differs from Stage 6A")
    counts = audit()
    counts["original_seeds"] = 0
    for case in (*initial.values(), *extension["cases"].values()):
        w1, init = case["primary"]["w1"], case["initialization"]
        groups = w1["kmeans_groups"]
        require(init["accounts"] == w1["accounts"] and init["reference_seed"] == 42
                and init["planned"] == 10 and [r["seed"] for r in init["runs"]] ==
                (list(range(10)) if groups else []), "Original seed schedule differs")
        scores = []
        for entry in init["runs"]:
            require(list(map(sum, entry["primary_by_seed"])) == [g["accounts"] for g in groups],
                    "Original seed margins differ")
            value = validate_score(entry, init["accounts"], "primary_by_seed")
            if value is not None:
                scores.append(float(value))
        summary = (dict(min=min(scores), max=max(scores), mean=mean(scores), population_sd=pstdev(scores))
                   if scores else None)
        require(init["valid"] == len(scores) and init.get("ari") == summary, "Seed summary differs")
        counts["original_seeds"] += len(scores)
    return counts
