"""One row definition per table for all three export formats."""
import csv
from dataclasses import dataclass
from io import StringIO
import re

from .data import DATES, WINDOWS, decimal, difference, percent, score


@dataclass(frozen=True)
class Table:
    number: str
    title: str
    columns: tuple
    rows: list
    note: str
    layout: str


METHODS = ("A is the count threshold. B is supplementary log-count K-Means. "
           "C is two-feature K-Means. ARI denotes adjusted Rand index.")
GATES = ("NA indicates an inconclusive estimate. Flask lacks a fit. "
         "The pandas C group of one fails the paired minimum. "
         "Differences use unrounded scores.")


def tables(cases):
    dataset, main, component, sensitivity, init, findings = [], [], [], [], [], []
    for case in cases:
        for i, w in enumerate(WINDOWS):
            row, cov = case.primary[w], case.coverage
            dataset.append((case.name, w.upper(), row["retained"], row["accounts"], row["single"],
                            row["accounts"] - row["single"], cov[w + "_only"], cov["returning"],
                            percent(cov["returning_fraction_" + w])))
        full = case.full
        main.append((case.name, case.cohort, full["n"], decimal(score(full, "A")),
                     decimal(score(full, "C")), decimal(difference(full, "C-A"), True)))
        component.append((case.name, full["n"], *(decimal(score(full, m)) for m in "ABC"),
                          *(decimal(difference(full, key), True) for key in ("B-A", "C-B", "C-A"))))
        for name, row in case.comparisons.items():
            sensitivity.append((case.name, name, row["n"], *(decimal(score(row, m)) for m in "ABC"),
                                decimal(difference(row, "C-A"), True)))
        for method, seeds in case.seeds.items():
            init.append((case.name, method, seeds["accounts"], f'{seeds["valid"]}/{seeds["planned"]}',
                         *(decimal(seeds.get("ari", {}).get(k))
                           for k in ("min", "max", "mean", "population_sd"))))
        diff = difference(full, "C-A")
        if diff is None:
            finding = ("No eligible comparison." if score(full, "A") is None
                       else f'Only A qualified in the primary comparison (ARI {decimal(score(full, "A"))}).')
        else:
            higher = "C" if diff > 0 else "A"
            finding = f"{higher} had higher agreement (C - A = {decimal(diff, True)})."
        limits = {
            "Flask": "One returner and no usable W1 split.",
            "pytest": "At the sample minimum. Filtering removes one returner and precludes scoring.",
            "Django": "The post-hoc grouping of log volume changes the comparison with C.",
            "pandas": "A singleton in the paired W1 partition prevents scoring C.",
            "NumPy": "The sign reverses on common returners before any change in assignments.",
            "scikit-learn": "Agreement on returners excludes entrants and departures.",
        }
        findings.append((case.name, finding, limits[case.name]))

    yield Table("1", "Dataset characteristics by repository and window",
                ("Repository", "Window", "Commits", "Eligible", "Single", "Repeat", "Only", "Both", "Share"),
                dataset, "Eligible accounts have one (Single) or multiple (Repeat) retained commits. "
                "Only and Both indicate participation in one window or both windows of the same repository. "
                "Share divides the returning count (Both) by Eligible in that row. "
                "Flask and pytest are original cases. The other four are replications.", "llrrrrrrr")
    yield Table("2", "Account measures within one repository and window",
                ("Measure", "Operational definition", "Interpretation and limits"), [
                    ("C", "Number of distinct retained commits.",
                     "Recorded volume. Integration practices affect the count."),
                    ("D", "Distinct UTC dates of the retained committer timestamps.",
                     "Recorded dates cannot measure hours worked."),
                    ("C/D", "Mean commits per recorded date for this account.",
                     "Intensity conditional on a recorded date. C equals D times this ratio."),
                    ("M", "Retained commits with more than one parent.",
                     "Used in the exclusion check. Squash merges may have a single parent.")],
                "UTC denotes Coordinated Universal Time. The feature symbol C denotes a count. "
                "Method C denotes a model. These measures cannot establish competence.", "lXX")
    yield Table("3", "Experimental configuration and comparison rules", ("Step", "Specification"), [
        ("Design", "Six separate repository histories. Original cases use v1.0, replications E1.0. "
         "S1.0 adds B after observing the primary outcomes."),
        ("Windows", f"W1 [{DATES[0]}, {DATES[1]}) and W2 [{DATES[1]}, {DATES[2]}). "
         "Each spans 56 days. Boundaries are midnight UTC with the end excluded."),
        ("Selection", "One fixed tip per case. Deduplicate commits, verify coverage, exclude invalid "
         "records, unlinked authors and detected bots. Retain accounts with at least one commit."),
        ("Fitting", "Use all eligible W1 accounts. Apply frozen rules in W2 before matching within repository."),
        ("A", "Choose the W1 count cutoff below the maximum minimizing group size imbalance. "
         "Keep equal counts together and choose the smaller cutoff on ties."),
        ("B and C", "B uses ln(C). C uses ln(D) and ln(C/D). Drop constant W1 columns. "
         "Standardize with W1 means and population standard deviations."),
        ("K-Means", "scikit-learn 1.7.2, two groups, Euclidean distance, Lloyd iterations, k-means++, "
         "20 initializations, seed 42, one thread. Use the nearest frozen center."),
        ("Evaluation", "Adjusted Rand index (ARI) on matched accounts. Require verified windows, a valid "
         "fit, at least ten returners and at least two per paired group in each window."),
        ("Sensitivity", "Exclude multi-parent commits in both windows and refit on filtered W1. "
         "Compare both sets of assignments on common returners without further fitting. "
         "Separately compare W1 seeds 0 to 9 with seed 42.")],
        "The original comparison is A versus C. B and its contrasts are supplementary.", "lX")
    yield Table("4", "Primary temporal agreement on returning accounts",
                ("Repository", "Study", "n", "ARI A", "ARI C", "C - A"), main,
                "A is the volume threshold. C is two-feature K-Means. n counts paired accounts. "
                "ARI denotes adjusted Rand index. " + GATES, "llrrrr")
    yield Table("5", "Supplementary post-hoc component comparison",
                ("Repository", "n", "ARI A", "ARI B", "ARI C", "B - A", "C - B", "C - A"), component,
                METHODS + " Within each case all three use the same n returning accounts. " + GATES, "lrrrrrrr")
    yield Table("6a", "Sensitivity to multi-parent commits and returning populations",
                ("Repository", "Population", "n", "ARI A", "ARI B", "ARI C", "C - A"), sensitivity,
                METHODS + " Full includes multi-parent commits. Filtered excludes them. The common rows "
                "restrict each rule to shared returners without further fitting. n counts paired accounts. "
                "The nine-account pytest samples fail the minimum of ten. " + GATES, "llrrrrr")
    yield Table("6b", "Initialization agreement within the first window",
                ("Repository", "Method", "W1 n", "Valid", "Min", "Max", "Mean", "SD"), init,
                "B is post-hoc log-volume K-Means. C is two-feature K-Means. Compare W1 partitions "
                "for seeds 0 to 9 with seed 42. SD is the population standard deviation of eligible "
                "adjusted Rand indices. NA indicates no fit in Flask or a singleton group for pandas C.",
                "llrrrrrr")
    yield Table("7", "Primary findings and limits of interpretation",
                ("Repository", "Observation", "Limitation"), findings,
                "A denotes the count threshold and C the two-feature model. ARI denotes adjusted Rand index. "
                "Differences are descriptive. No case establishes general superiority or professional expertise.",
                "lXX")


def latex(text):
    escape = {"%": r"\%", "&": r"\&", "_": r"\_", "#": r"\#", "$": r"\$"}
    result = "".join(escape.get(c, c) for c in str(text))
    return re.sub(r"[+-]?\d\.\d{6}", lambda m: "$" + m.group() + "$", result)


def exports(table):
    title = f"Table {table.number}. {table.title}"
    out = StringIO()
    csv.writer(out, lineterminator="\n").writerows([table.columns, *table.rows])
    lines = ["# " + title, "", "| " + " | ".join(table.columns) + " |",
             "| " + " | ".join("---:" if c == "r" else "---" for c in table.layout) + " |"]
    for row in table.rows:
        lines.append("| " + " | ".join(map(str, row)) + " |")
    md = "\n".join([*lines, "", table.note, ""])
    # The host template controls numbering. Use full text width for paired numeric columns.
    spec = ("@{}" if "X" in table.layout else r"@{\extracolsep{\fill}}") + table.layout
    env = "tabularx" if "X" in spec else "tabular*"
    spec = spec.replace("X", r">{\raggedright\arraybackslash}X")
    sep = "5pt" if env == "tabularx" else "2pt"
    tex = [r"% Requires booktabs and tabularx.", r"\begin{table*}[tbp]", r"\centering",
           r"\caption{" + latex(table.title) + "}", r"\label{tab:activity-" + table.number + "}",
           r"\small\setlength{\tabcolsep}{" + sep + "}"]
    panel = table.number.startswith("6")
    if panel:
        tex = [r"\par\smallskip\textbf{Panel " + table.number[-1].upper() + ". " +
               latex(table.title) + r"}\par\smallskip"]
    tex.extend([r"\begin{" + env + r"}{\linewidth}{" + spec + r"@{}}", r"\toprule",
                " & ".join(map(latex, table.columns)) + r" \\", r"\midrule"])
    for i, row in enumerate(table.rows):
        if i and row[0] != table.rows[i-1][0]:
            tex.append(r"\addlinespace[1.5pt]" if panel else r"\addlinespace[3pt]")
        tex.append(" & ".join(map(latex, row)) + r" \\")
    tex.extend([r"\bottomrule", r"\end{" + env + "}", r"\par\smallskip",
                r"\begin{minipage}{\linewidth}\footnotesize " + latex(table.note),
                r"\end{minipage}\par"])
    if not panel:
        tex.append(r"\end{table*}")
    return {"markdown": md, "csv": out.getvalue(), "latex": "\n".join(tex) + "\n"}


SENSITIVITY_TEX = r"""% Include from the project root. Both panels share one table number.
\begin{table*}[tbp]
\centering
\caption{Sensitivity to population, commit filtering and initialization}
\label{tab:activity-6}
\footnotesize\setlength{\tabcolsep}{2pt}
\input{tables/latex/table6a.tex}
\input{tables/latex/table6b.tex}
\end{table*}
"""
