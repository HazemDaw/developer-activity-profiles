"""Repository-level figures. Source numbers enter through validated public case objects."""
from .canvas import BLUE, GRAY, GRID, INK, METHOD, RED, TEAL, WHITE, Figure
from .data import DATES, WINDOWS, decimal, difference, percent, score


def pipeline(cases):
    fig = Figure("01", "From repository histories to temporal agreement", "Study design", 710)
    fig.group("primary")
    fig.text(26, 119, "PRIMARY PROCEDURE", 16, TEAL, True)
    originals = sum(c.cohort == "Original" for c in cases)
    steps = [
        (f"{len(cases)} separate GitHub repositories",
         (f"{originals} original and {len(cases)-originals} replication cases. One tip per case.",)),
        ("Collect and verify two 56-day windows",
         (f"W1   [{DATES[0]}, {DATES[1]})    UTC",
          f"W2   [{DATES[1]}, {DATES[2]})    UTC")),
        ("Filter commits and calculate features",
         ("Keep linked authors, remove bots and duplicates.",
          "Calculate counts, recorded dates and their ratio.")),
        ("Fit on all eligible W1 accounts",
         ("Include accounts with one retained commit.", "Freeze the threshold, scaling and centers.")),
        ("Assign W2, then match returners",
         ("Apply W1 rules unchanged. Match accounts", "within repository across the two windows.")),
        ("Check feasibility and evaluate agreement",
         ("Require valid fits and at least 10 returners, with",
          "at least 2 per paired group in each window."))]
    for i, (title, rows) in enumerate(steps):
        y = 163 + 83*i
        if i < len(steps) - 1:
            fig.line(42, y+13, 42, y+53, GRAY, 1.5)
            fig.triangle(42, y+55, 4, GRAY, 1)
        fig.circle(42, y-6, 16, INK)
        fig.text(42, y, i+1, 17, WHITE, True, "middle")
        fig.text(73, y, title, 19, INK, True)
        for k, row in enumerate(rows):
            fig.text(73, y+24+21*k, row, 16, GRAY)
    fig.line(552, 110, 552, 628)
    fig.group("methods")
    fig.text(584, 119, "PRIMARY METHODS", 16, TEAL, True)
    for m, y, label, info in (("A", 159, "Commit-volume threshold", "Split by retained commit count."),
                              ("C", 228, "Two-feature K-Means", "Use log date count and log intensity.")):
        fig.mark(593, y-6, m)
        fig.text(612, y, f"{m}   {label}", 18, METHOD[m], True)
        fig.text(612, y+24, info, 16, GRAY)
    fig.line(584, 282, 974, 282)
    fig.text(584, 315, "PRESPECIFIED SENSITIVITY CHECKS", 16, TEAL, True)
    for i, s in enumerate(("Vary W1 initialization against seed 42.", "Remove multi-parent commits and refit.",
                           "Compare both sets of assignments on", "shared returners without further fitting.")):
        fig.text(584, 351+25*i, s, 17)
    fig.group("post-hoc")
    fig.rect(577, 463, 397, 164, "#edf5f4")
    fig.text(593, 493, "SUPPLEMENTARY  /  POST HOC", 16, TEAL, True)
    fig.mark(601, 523, "B")
    fig.text(620, 529, "B   Log-volume K-Means", 18, TEAL, True)
    for i, s in enumerate(("Use the same W1 and W2 procedure", "to compare A, B and C after the", "primary results were known.")):
        fig.text(593, 556+23*i, s, 17)
    fig.note("Evaluate the adjusted Rand index (ARI) on the same returners. Omit scores that fail the checks.")
    return fig


def grid(fig, start, width, maximum, ticks, top, baseline):
    for value in ticks:
        x = start + width * value / maximum
        fig.line(x, top, x, baseline, GRAY if value == 0 else GRID)
        fig.text(x, baseline+24, value, 15, GRAY, align="middle")


def overview(cases):
    fig = Figure("02", "Retained commits and eligible accounts", "Dataset", 592)
    fig.group("axes")
    for x, label, color in [(26, "W1   First 56 days", INK), (264, "W2   Next 56 days", "#75909e")]:
        fig.rect(x, 105, 26, 13, color)
        fig.text(x+36, 118, label, 17)
    panels = [(200, "Retained commits", "retained", 600, 150),
              (620, "Eligible accounts", "accounts", 80, 20)]
    for x, title, key, maximum, tick in panels:
        fig.text(x, 161, title, 18, INK, True)
        grid(fig, x, 310, maximum, range(0, maximum+1, tick), 178, 505)
    for i, case in enumerate(cases):
        fig.group(case.name)
        y = 205 + i*54
        fig.text(26, y+6, case.name, 18, INK, True)
        for x, _, key, maximum, _ in panels:
            for j, w in enumerate(WINDOWS):
                v = case.primary[w][key]
                width = 310 * v / maximum
                center = y + (2*j-1)*10
                fig.rect(x, center-7, width, 14, (INK, "#75909e")[j])
                fig.rect(x+width+3, center-9, len(str(v))*11+8, 18, WHITE)
                fig.text(x+width+7, center+5, v, 16)
    fig.note("An account qualifies with one retained commit. Counts are separate for each repository and window.")
    return fig


def returning(cases):
    fig = Figure("03", "Which accounts returned in the second window?", "Account overlap", 592)
    fig.group("axes")
    fig.text(26, 121, "Accounts per repository", 18, INK, True)
    fig.text(780, 121, "Returning share", 18, INK, True)
    labels = ["W1 only", "Both windows", "W2 only", "Of W1", "Of W2"]
    for x, label in zip((192, 390, 588, 856, 966), labels):
        fig.text(x, 160, label, 16, TEAL if label == labels[1] else GRAY, True,
                 "end" if x > 750 else "start")
    fig.line(26, 176, 974, 176)
    fig.line(750, 105, 750, 505)
    for i, case in enumerate(cases):
        fig.group(case.name)
        y = 203 + i*55
        fig.text(26, y+6, case.name, 18, INK, True)
        for k, key in enumerate(("w1_only", "returning", "w2_only")):
            x = 192+k*198
            count = case.coverage[key]
            if count:
                fig.rect(x, y-7, count*2, 14, TEAL if k == 1 else "#8398a4")
            fig.text(x+count*2+8, y+6, count, 17, INK, k == 1)
        for j, w in enumerate(WINDOWS):
            fig.text(856+j*110, y+6, percent(case.coverage["returning_fraction_" + w]),
                     18, INK, align="end")
        if i < len(cases)-1:
            fig.line(26, y+27, 974, y+27, "#e1e9ed")
    fig.note("Bars use the same zero-based count scale. Each percentage divides the shared count by that window's total.",
             "W1 and W2 are consecutive 56-day windows. No account is linked across repositories.")
    return fig


def comparison(cases, methods):
    primary = methods == "AC"
    fig = (Figure("04", "Temporal agreement among returning accounts", "Primary comparison", 662)
           if primary else Figure("05", "Grouping by volume or by two activity features",
                                  "Supplementary  /  post hoc", 662))
    labels = {"A": "Count threshold", "B": "Log-volume K-Means", "C": "Two-feature K-Means"}
    for m, x in zip(methods, (34, 346, 662)):
        fig.mark(x, 112, m)
        fig.text(x+18, 118, f"{m}   {labels[m]}", 17, METHOD[m], True)
    fig.group("axes")
    start, end = 214, (705 if primary else 615)
    def position(v):
        return start + (v+.5)*(end-start)/1.5

    columns = (848, 972) if primary else (744, 859, 974)
    for x, text in [(26, "Repository"), (160, "n"), (start, "Adjusted Rand index (ARI)")]:
        fig.text(x, 161, text, 16, GRAY, True)
    for x, m in zip(columns, methods):
        fig.text(x, 161, "ARI " + m, 16, METHOD[m], True, "end")
    fig.line(26, 176, 974, 176)
    for y, label in ((201, "ORIGINAL"), (349, "REPLICATION")):
        fig.text(26, y, label, 15, TEAL, True)
    for tick in (-.5, -.25, 0, .25, .5, .75, 1):
        x = position(tick)
        fig.line(x, 190, x, 557, INK if not tick else GRID, 1.8 if not tick else 1)
        fig.text(x, 581, f"{tick:g}", 15, GRAY, align="middle")
    for case, y in zip(cases, (233, 289, 377, 428, 479, 530), strict=True):
        fig.group(case.name)
        fig.text(26, y+6, case.name, 18, INK, True)
        fig.text(174, y+6, case.full["n"], 17, GRAY, align="end")
        pairs = []
        for m, x, shift in zip(methods, columns, (-7, 7) if primary else (-16, 0, 16), strict=True):
            value = score(case.full, m)
            fig.text(x, y+6, decimal(value) if value is not None else "NA", 17,
                     INK if value is not None else GRAY, align="end")
            if value is not None:
                pairs.append((position(value), y+shift, m))
        if primary and len(pairs) == 2:
            fig.line(*pairs[0][:2], *pairs[1][:2], "#899da6", 2)
        for x, cy, m in pairs:
            fig.mark(x, cy, m, 6)
        if not pairs:
            fig.rect(start-7, y-15, end-start+14, 31, WHITE)
            fig.text((start+end)/2, y+5, "Inconclusive   /   no fit", 16, GRAY, align="middle")
    if primary:
        fig.note("n counts returners. NA means inconclusive. Flask lacks a fit. The paired W1 group of one rules out C in pandas.",
                 "Higher ARI indicates greater partition agreement. Negative values fall below the chance reference.")
    else:
        fig.note("B uses ln(C) and method C uses ln(D) and ln(C/D), standardized in W1. C counts commits and D counts dates.",
                 "n counts returners. NA means inconclusive. Flask lacks a fit. A paired singleton prevents scoring C in pandas.")
    return fig


def matrices(cases, variant):
    number, label = {"Full": ("06", "Primary returners"),
                     "Full/common": ("06b", "Original fits on common returners"),
                     "Filtered": ("06c", "Filtered fits on filtered and common returners")}[variant]
    fig = Figure(number, "Account transitions from W1 to W2", label, 716)
    fig.text(26, 117, "Rows show W1 groups. Columns show W2 groups. Each cell counts returning accounts.", 17)
    cols = (295, 562, 829)
    for x, m, label in zip(cols, "ABC", ("Count threshold", "Log count, post hoc", "Two features")):
        fig.mark(x-89, 150, m)
        fig.text(x-72, 156, m + "   " + label, 16, METHOD[m], True)
        for j in range(2):
            fig.text(x-45+58*j, 184, j, 15, GRAY, True, "middle")
    fig.text(26, 156, "Repository", 16, GRAY, True)
    fig.text(161, 156, "n", 16, GRAY, True)
    # A single scale across all panels. Never treat a missing matrix as four zeros.
    peak = max(v for c in cases for row in c.comparisons.values()
               for item in row["methods"].values() for pair in item["transitions"] or [] for v in pair)
    for i, case in enumerate(cases):
        fig.group(case.name)
        y = 228+i*74
        result = case.comparisons[variant]
        fig.line(26, y-37, 974, y-37)
        fig.text(26, y+6, case.name, 18, INK, True)
        fig.text(176, y+6, result["n"], 17, GRAY, align="end")
        for x, m in zip(cols, "ABC"):
            item = result["methods"][m]
            matrix = item["transitions"]
            if matrix is None:
                fig.text(x+17, y+5, "No W1 fit", 16, GRAY, align="middle")
                continue
            for r, pair in enumerate(matrix):
                cy = y-16+r*32
                fig.text(x-97, cy+5, r, 15, GRAY, True, "middle")
                for j, v in enumerate(pair):
                    cx = x-45+j*58
                    color = shade(v / peak)
                    fig.rect(cx-28, cy-15, 56, 30, color)
                    fig.text(cx, cy+6, v, 18, WHITE if v/peak >= .55 else "#030b10", True, "middle")
            status = "Eligible" if "ari" in item else ("n < 10" if result["n"] < 10 else "Group < 2")
            fig.text(x+56, y+5, status, 15, GRAY if "ari" in item else RED, "ari" not in item)
    fig.note(f"Shared shading scale from 0 to {peak} accounts. n counts paired accounts. Group labels 0 and 1 are local to each fit.",
             "Eligible indicates a reportable adjusted Rand index. A score can be unavailable even when counts are known.")
    return fig


def shade(t):
    return "#" + "".join(f"{round(a+(b-a)*t):02x}" for a, b in
                         zip((239, 244, 247), (7, 33, 56)))


def numpy_sensitivity(cases):
    case = next(c for c in cases if c.repo == "numpy/numpy")
    fig = Figure("07", "The NumPy contrast reverses on shared returners", "Sensitivity analysis", 574)
    fig.text(26, 119, "Difference in adjusted Rand index (ARI) between two-feature K-Means (C) and the count threshold (A).", 17)
    zero, unit = 617, 460
    fig.text(26, 162, "Population and assignments", 16, GRAY, True)
    fig.text(359, 162, "n", 16, GRAY, True)
    fig.text(zero-117, 162, "Higher A", 16, BLUE, True, "middle")
    fig.text(zero+117, 162, "Higher C", 16, RED, True, "middle")
    fig.text(974, 162, "C minus A", 16, INK, True, "end")
    for v in (-.5, -.25, 0, .25, .5):
        x = zero+v*unit
        fig.line(x, 179, x, 461, INK if v == 0 else GRID, 1.8 if v == 0 else 1)
        fig.text(x, 484, f"{v:g}", 16, GRAY, align="middle")
    for i, (variant, label, detail) in enumerate((
            ("Full", "Primary population", "Original assignments"),
            ("Full/common", "Common returners", "Same assignments, fewer accounts"),
            ("Filtered/common", "Common returners", "Recomputed features and refitted rules"))):
        fig.group(variant.replace("/", "-"))
        row = case.comparisons[variant]
        value = difference(row, "C-A")
        y = 214 + 104*i
        fig.text(26, y-3, label, 18, INK, True)
        fig.text(26, y+21, detail, 15, GRAY)
        fig.text(374, y+6, row["n"], 18, INK, align="end")
        fig.rect(zero+min(0, value)*unit, y-11, abs(value)*unit, 22, RED if value > 0 else BLUE)
        fig.text(974, y+6, decimal(value, True), 18, INK, True, "end")
    fig.note("The sign changes when the population is restricted. The final row excludes multi-parent commits in both windows.",
             "n counts returners. No fit uses the common subset alone. Differences use unrounded scores.")
    return fig


def initialization(cases):
    fig = Figure("08", "Agreement with the seed-42 partition in W1", "Initialization sensitivity", 682)
    for x, m, label in ((34, "B", "Log-volume K-Means (post hoc)"), (477, "C", "Two-feature K-Means")):
        fig.mark(x, 112, m)
        fig.text(x+18, 118, m + "   " + label, 17, METHOD[m], True)
    fig.text(26, 162, "Repository", 16, GRAY, True)
    fig.text(210, 162, "W1 n", 16, GRAY, True, "end")
    fig.text(266, 162, "Rule", 16, GRAY, True, "middle")
    fig.text(586, 155, "W1 refit seed", 16, GRAY, True, "middle")
    for j in range(10):
        fig.text(334+56*j, 181, j, 16, INK, True, "middle")
    fig.text(966, 162, "Valid", 16, GRAY, True, "end")
    partial = set()
    for i, case in enumerate(cases):
        fig.group(case.name)
        y = 226 + i*65
        fig.line(26, y-33, 974, y-33)
        fig.text(26, y+6, case.name, 18, INK, True)
        fig.text(210, y+6, case.primary["w1"]["accounts"], 17, INK, align="end")
        for m, shift in (("B", -14), ("C", 14)):
            seeds = case.seeds[m]
            fig.text(266, y+shift+6, m, 17, METHOD[m], True, "middle")
            fig.text(966, y+shift+6, f'{seeds["valid"]}/{seeds["planned"]}', 17, INK, align="end")
            if not seeds["valid"]:
                why = "No W1 fit" if not seeds["runs"] else "Paired group below two"
                fig.text(586, y+shift+5, "Unavailable   /   " + why, 16, GRAY, align="middle")
                continue
            for entry in seeds["runs"]:
                x = 334+56*entry["seed"]
                fig.mark(x, y+shift, m, 7)
                if entry["ari"] != 1:
                    partial.add(decimal(entry["ari"]))
                    fig.mark(x, y+shift+.5, m, 3, WHITE)
    value, = partial
    fig.note(f"Filled symbols indicate an adjusted Rand index of 1.000000. Open symbols indicate {value}.",
             "Each seed uses the same eligible W1 accounts (n). This comparison measures initialization alone.")
    return fig


def drawings(cases):
    return [pipeline(cases), overview(cases), returning(cases), comparison(cases, "AC"),
            comparison(cases, "ABC"), matrices(cases, "Full"), numpy_sensitivity(cases),
            initialization(cases), matrices(cases, "Full/common"), matrices(cases, "Filtered")]
