"""Read the public case reports only. No acquisition, fitting or private replay imports."""
from dataclasses import dataclass
from hashlib import sha256
import json
from statistics import mean, pstdev

from scripts.verify_stage6d import ROOT, audit, check, validate_score

ORIGINAL = {"pallets/flask": "Flask", "pytest-dev/pytest": "pytest"}
REPLICATION = {"django/django": "Django", "pandas-dev/pandas": "pandas",
               "numpy/numpy": "NumPy", "scikit-learn/scikit-learn": "scikit-learn"}
NAMES = ORIGINAL | REPLICATION
DATES = ("2026-06-01", "2026-07-27", "2026-09-21")
WINDOWS = ("w1", "w2")
VARIANTS = ("Full", "Filtered", "Full/common", "Filtered/common")
REFERENCES = ("stage5b_v1.json", "stage5c/coverage.json", "stage5c/flask.json",
              "stage5c/pytest.json", "stage6a/results.json", "stage6b3b/coverage.json",
              "stage6b4/results.json", "stage6d/results.json")


def read(path):
    return json.loads((ROOT / path).read_bytes())


def check_fingerprint():
    manifest = json.loads((ROOT.parent / "scripts/reconstruction.json").read_bytes())
    hashes = {p: sha256((ROOT / p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
              for p in REFERENCES}
    encoded = json.dumps(hashes, sort_keys=True, separators=(",", ":")) + "\n"
    check(sha256(encoded.encode()).hexdigest() == manifest["fingerprints"]["published_references"],
          "Reference fingerprint changed. Review sources before regenerating.")


def score(row, method):
    return row["methods"][method].get("ari")


def difference(row, key):
    return row["differences"].get(key, {}).get("value")


def decimal(number, signed=False):
    if number is None:
        return "NA"
    return f"{number:+.6f}" if signed and number else f"{number:.6f}"


def percent(fraction):
    return f"{fraction:.2%}"


@dataclass(frozen=True)
class Case:
    repo: str
    primary: dict
    comparisons: dict
    seeds: dict

    @property
    def name(self):
        return NAMES[self.repo]

    @property
    def cohort(self):
        return "Original" if self.repo in ORIGINAL else "Replication"

    @property
    def full(self):
        return self.comparisons["Full"]

    @property
    def coverage(self):
        return self.primary["coverage"]


def validate_initialization(item, sizes, n):
    check(item["accounts"] == n and item["planned"] == 10 and item["reference_seed"] == 42,
          "Seed population or reference differs")
    check([x["seed"] for x in item["runs"]] == (list(range(10)) if sizes else []),
          "Incorrect initialization schedule")
    scores = []
    for entry in item["runs"]:
        check(list(map(sum, entry["primary_by_seed"])) == sizes, "Reference margins differ")
        value = validate_score(entry, n, "primary_by_seed")
        if value is not None:
            scores.append(float(value))
    summary = (dict(min=min(scores), max=max(scores), mean=mean(scores), population_sd=pstdev(scores))
               if scores else None)
    check(item["valid"] == len(scores) and item.get("ari") == summary, "Seed summary differs")


def validate_population(case, reference, windows):
    coverage = case.coverage
    n = coverage["returning"]
    for i, w in enumerate(WINDOWS):
        row, expected = case.primary[w], reference["primary"][w]
        check((expected["start_utc"], expected["end_utc"]) ==
              tuple(day + "T00:00:00Z" for day in DATES[i:i+2]), "Window differs")
        check(windows[w]["coverage"] == "complete", "Incomplete coverage")
        source = windows[w]
        if case.repo in ORIGINAL:
            counts = source["retained"], source["eligible_accounts"], source["one_commit"]
        else:
            counts = source["counts"]["retained"], source["accounts"], source["single"]
        check(counts == (row["retained"], row["accounts"], row["single"]), "Window counts differ")
        check(n + coverage[w + "_only"] == row["accounts"]
              and n / row["accounts"] == coverage["returning_fraction_" + w], "Return rates differ")
    for method, init in case.seeds.items():
        validate_initialization(init, case.primary["w1"]["sizes"][method], case.primary["w1"]["accounts"])
    check(case.comparisons["Filtered"] == case.comparisons["Filtered/common"],
          "The shared filtered panel needs separate populations")


def load():
    check_fingerprint()
    # The independent pair-count verifier checks all temporal margins, gates, original
    # A/C scores, B, contrast signs, exact fractions, common populations and omissions.
    counts = audit()
    first = read("stage6a/results.json")
    extra = read("stage6b4/results.json")
    supplement = read("stage6d/results.json")
    check(first["protocol"] == "1.0" and first["cases"].keys() == ORIGINAL.keys()
          and extra["protocol"] == "E1.0" and extra["synthetic"] is False
          and extra["cases"].keys() == REPLICATION.keys(), "Historical case classification differs")
    check(supplement["post_hoc"] is True and supplement["supplement"] == "S1.0"
          and supplement["cases"].keys() == NAMES.keys(), "Supplement classification differs")
    coverage = {c["repo"]: c for c in read("stage5b_v1.json")["cases"]}
    coverage.update(read("stage6b3b/coverage.json")["cases"])
    cases = []
    for repo in NAMES:
        ref = (first if repo in ORIGINAL else extra)["cases"][repo]
        if repo in ORIGINAL:
            primary = dict(ref["primary"], data_kind="collected")
            primary.pop("retained")
            check(primary == read(f"stage5c/{repo.split('/')[1]}.json"), "Stage 5C differs")
        s = supplement["cases"][repo]
        rows = [s["primary"]["temporal"], s["merge_excluded"]["temporal"],
                s["common"]["primary"], s["common"]["merge_excluded"]]
        case = Case(repo, s["primary"], dict(zip(VARIANTS, rows, strict=True)),
                    {"B": s["initialization_B"], "C": ref["initialization"]})
        validate_population(case, ref, coverage[repo]["windows"])
        cases.append(case)
    counts["original_seeds"] = sum(c.seeds["C"]["valid"] for c in cases)
    return cases, counts
