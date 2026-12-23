"""Audit generated text and mark positions against public evidence, without plotting packages."""
import csv
from pathlib import Path
import struct
import unittest
from xml.etree import ElementTree as ET
from unittest.mock import patch

from scripts.generate_figures import text_files
from scripts.publication.data import load, read, validate_initialization
from scripts.publication.plots import drawings

ROOT = Path(__file__).resolve().parents[1]


def nodes(group, kind):
    return group.findall("{*}" + kind)


def labels(group):
    return [t.text.replace("−", "-") for t in nodes(group, "text")]


def group(svg, key):
    return svg.find(f"{{*}}g[@id='{key}']")


def number(value):
    return "NA" if value is None else f"{value:.6f}"


def csv_rows(key):
    with (ROOT / f"tables/csv/table{key}.csv").open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


class PublicationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases, cls.counts = load()
        cls.refs = read("stage6d/results.json")["cases"]
        cls.graphics = {p.stem[6:]: ET.parse(p).getroot()
                        for p in (ROOT / "figures/svg").glob("figure*.svg")}

    def test_committed_text_is_current(self):
        for name, body in text_files(self.cases, drawings(self.cases)):
            with self.subTest(path=name):
                self.assertEqual((ROOT / name).read_bytes(), body)

    def test_formats_and_print_resolution(self):
        self.assertEqual(set(self.graphics), {"01", "02", "03", "04", "05", "06", "06b", "06c", "07", "08"})
        for key, svg in self.graphics.items():
            pdf = (ROOT / f"figures/pdf/figure{key}.pdf").read_bytes()
            self.assertTrue(pdf.startswith(b"%PDF-") and b"/FontFile2" in pdf)
            self.assertNotIn(b"/Subtype /Image", pdf)
            self.assertTrue(svg.findall(".//{*}text"))
            self.assertFalse(svg.findall(".//{*}image"))
            png = (ROOT / f"figures/png/figure{key}.png").read_bytes()
            w, h = struct.unpack(">II", png[16:24])
            self.assertGreaterEqual(w, 2700)
            self.assertAlmostEqual(h, w*int(svg.get("height"))/1000, delta=1)
            offset = png.index(b"pHYs") + 4
            x, y, unit = struct.unpack_from(">IIB", png, offset)
            self.assertEqual((unit, x), (1, y))
            self.assertGreaterEqual(x*.0254, 300)
        self.assertTrue((ROOT / "figures/preview.png").is_file())

    def test_scope_and_windows(self):
        self.assertEqual([c.cohort for c in self.cases], ["Original"]*2 + ["Replication"]*4)
        self.assertEqual([c.name for c in self.cases],
                         ["Flask", "pytest", "Django", "pandas", "NumPy", "scikit-learn"])
        primary = labels(group(self.graphics["01"], "primary"))
        self.assertIn("W1   [2026-06-01, 2026-07-27)    UTC", primary)
        self.assertIn("W2   [2026-07-27, 2026-09-21)    UTC", primary)
        self.assertIn("PRIMARY COMPARISON", labels(group(self.graphics["04"], "heading")))
        self.assertIn("SUPPLEMENTARY  /  POST HOC", labels(group(self.graphics["05"], "heading")))
        self.assertIn("B   Log-volume K-Means", labels(group(self.graphics["01"], "post-hoc")))

    def test_bar_lengths_populations_and_both_denominators(self):
        rows = csv_rows("1")
        for i, c in enumerate(self.cases):
            full = self.refs[c.repo]["primary"]
            data = group(self.graphics["02"], c.name)
            bars = [b for b in nodes(data, "rect") if b.get("height") == "14"]
            expected = []
            for key, limit in (("retained", 600), ("accounts", 80)):
                for w in ("w1", "w2"):
                    count = full[w][key]
                    self.assertAlmostEqual(float(bars[len(expected)].get("width")), 310*count/limit, places=3)
                    expected.append(str(count))
            self.assertEqual(labels(data), [c.name, *expected])
            paired = full["temporal"]["n"]
            sizes = [full[w]["accounts"] for w in ("w1", "w2")]
            counts = [sizes[0]-paired, paired, sizes[1]-paired]
            rates = [f"{paired/size:.2%}" for size in sizes]
            overlap = group(self.graphics["03"], c.name)
            self.assertEqual(labels(overlap), [c.name, *map(str, counts), *rates])
            self.assertEqual([int(b.get("width")) for b in nodes(overlap, "rect")], [2*n for n in counts if n])
            for j, w in enumerate(("w1", "w2")):
                row = rows[2*i+j]
                self.assertEqual(list(row.values()), [c.name, w.upper(), str(full[w]["retained"]),
                                 str(sizes[j]), str(full[w]["single"]), str(sizes[j]-full[w]["single"]),
                                 str(sizes[j]-paired), str(paired), rates[j]])

    def test_score_labels_positions_and_missing_marks(self):
        for key, methods, end in (("04", "AC", 705), ("05", "ABC", 615)):
            rows = csv_rows(key[1])
            for c, table in zip(self.cases, rows, strict=True):
                row = self.refs[c.repo]["primary"]["temporal"]
                g = group(self.graphics[key], c.name)
                text = labels(g)
                self.assertEqual(text[:2], [c.name, str(row["n"])])
                self.assertEqual(table["n"], text[1])
                for i, method in enumerate(methods):
                    score = row["methods"][method].get("ari")
                    self.assertEqual(text[i+2], number(score))
                    self.assertEqual(table["ARI " + method], number(score))
                    shape = {"A": "circle", "B": "rect", "C": "polygon"}[method]
                    marks = [n for n in nodes(g, shape) if n.get("fill") != "#ffffff"]
                    self.assertEqual(len(marks), int(score is not None))
                    if marks:
                        m = marks[0]
                        if method == "A":
                            x = float(m.get("cx"))
                        elif method == "B":
                            x = float(m.get("x")) + float(m.get("width"))/2
                        else:
                            x = float(m.get("points").split(",")[0])
                        self.assertAlmostEqual((x-214)*1.5/(end-214)-.5, score, places=6)
                for k in (("C-A",) if key == "04" else ("B-A", "C-B", "C-A")):
                    diff = row["differences"].get(k, {}).get("value")
                    self.assertEqual(table[k.replace("-", " - ")], f"{diff:+.6f}" if diff else number(diff))

    def test_every_transition_cell_and_omission(self):
        for key, variant in (("06", "Full"), ("06b", "Full/common"),
                             ("06c", "Filtered"), ("06c", "Filtered/common")):
            for c in self.cases:
                row = c.comparisons[variant]
                expected = [c.name, str(row["n"])]
                for m in "ABC":
                    item = row["methods"][m]
                    if item["transitions"] is None:
                        expected.append("No W1 fit")
                        continue
                    for i, pair in enumerate(item["transitions"]):
                        expected.extend(map(str, (i, *pair)))
                    expected.append("Eligible" if "ari" in item else ("n < 10" if row["n"] < 10 else "Group < 2"))
                self.assertEqual(labels(group(self.graphics[key], c.name)), expected)

    def test_sensitivity_and_numpy_reversal(self):
        rows = csv_rows("6a")
        for c in self.cases:
            for name, row in c.comparisons.items():
                table = rows.pop(0)
                self.assertEqual((table["Repository"], table["Population"], table["n"]),
                                 (c.name, name, str(row["n"])))
                for m in "ABC":
                    self.assertEqual(table["ARI " + m], number(row["methods"][m].get("ari")))
                diff = row["differences"].get("C-A", {}).get("value")
                self.assertEqual(table["C - A"], f"{diff:+.6f}" if diff else number(diff))
                if c.name == "NumPy" and name != "Filtered":
                    g = group(self.graphics["07"], name.replace("/", "-"))
                    self.assertEqual(labels(g)[-2:], [table["n"], table["C - A"]])
                    bar, = nodes(g, "rect")
                    self.assertAlmostEqual(float(bar.get("x")), 617 + min(diff, 0)*460, places=3)
                    self.assertAlmostEqual(float(bar.get("width")), abs(diff)*460, places=3)
        self.assertFalse(rows)

    def test_seed_symbols_and_summary(self):
        rows = csv_rows("6b")
        for c in self.cases:
            g = group(self.graphics["08"], c.name)
            for m, tag in (("B", "rect"), ("C", "polygon")):
                seeds = c.seeds[m]
                row = rows.pop(0)
                self.assertEqual(list(row.values())[:4], [c.name, m, str(seeds["accounts"]),
                                                         f'{seeds["valid"]}/10'])
                self.assertEqual(list(row.values())[4:], [number(seeds.get("ari", {}).get(k))
                                 for k in ("min", "max", "mean", "population_sd")])
                shapes = iter(nodes(g, tag))
                for item in seeds["runs"]:
                    if "ari" not in item:
                        continue
                    fills = [False] if item["ari"] == 1 else [False, True]
                    for hollow in fills:
                        mark = next(shapes)
                        self.assertEqual(mark.get("fill") == "#ffffff", hollow)
                        x = (float(mark.get("points").split(",")[0]) if m == "C" else
                             float(mark.get("x")) + float(mark.get("width"))/2)
                        self.assertEqual(x, 334 + 56*item["seed"])
                    if item["ari"] != 1:
                        self.assertIn(number(item["ari"]), " ".join(labels(group(self.graphics["08"], "notes"))))
                self.assertIsNone(next(shapes, None))
            self.assertEqual(labels(g).count("0/10"), sum(not s["valid"] for s in c.seeds.values()))
        self.assertFalse(rows)

    def test_contrasts_and_score_totals(self):
        self.assertEqual(self.counts, {"A": 17, "B": 17, "C": 13, "triples": 13,
                                      "B-A": 17, "C-B": 13, "C-A": 13,
                                      "seeds": 50, "original_seeds": 40})
        for row, c in zip(csv_rows("7"), self.cases, strict=True):
            diff = c.full["differences"].get("C-A")
            if diff:
                self.assertIn("C had higher" if diff["value"] > 0 else "A had higher", row["Observation"])

    def test_population_and_provenance_changes_stop_generation(self):
        def altered(report, change):
            def read_changed(path):
                result = read(path)
                if path == report:
                    change(result)
                return result
            return read_changed

        for path, change in (
            ("stage6d/results.json", lambda d: d.update(post_hoc=False)),
            ("stage6b4/results.json", lambda d: d["cases"].pop("numpy/numpy")),
            ("stage6b4/results.json", lambda d: d["cases"]["django/django"]["primary"]
             ["w2"].update(start_utc="2026-07-26T00:00:00Z")),
            ("stage6d/results.json", lambda d: d["cases"]["numpy/numpy"]["primary"]
             ["coverage"].update(returning_fraction_w1=0)),
            ("stage6d/results.json", lambda d: d["cases"]["numpy/numpy"]["common"]
             ["merge_excluded"].update(n=20)),
        ):
            with self.subTest(path=path), patch("scripts.publication.data.read", altered(path, change)):
                with self.assertRaises(ValueError):
                    load()

    def test_invalid_seed_cannot_be_rendered_as_zero(self):
        seeds = read("stage6b4/results.json")["cases"]["pandas-dev/pandas"]["initialization"]
        seeds["runs"][0]["ari"] = 0
        with self.assertRaisesRegex(ValueError, "gate failure"):
            validate_initialization(seeds, [61, 1], 62)

    def test_matrix_contrast(self):
        def luminance(rgb):
            channels = [v/255 for v in bytes.fromhex(rgb[1:])]
            linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in channels]
            return sum(a*b for a, b in zip(linear, (.2126, .7152, .0722)))
        for key in ("06", "06b", "06c"):
            for c in self.cases:
                g = group(self.graphics[key], c.name)
                for rect, text in zip(list(g), list(g)[1:]):
                    if rect.tag.endswith("rect"):
                        a, b = sorted(luminance(n.get("fill")) for n in (rect, text))
                        self.assertGreaterEqual((b+.05)/(a+.05), 4.5)
