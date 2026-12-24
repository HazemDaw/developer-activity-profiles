"""Regenerate Stage 6F from published aggregates with python -m scripts.generate_figures."""
import argparse
from pathlib import Path

from .publication.data import load
from .publication.plots import drawings
from .publication.tables import SENSITIVITY_TEX, exports, tables

ROOT = Path(__file__).resolve().parents[1]
EXT = {"csv": "csv", "markdown": "md", "latex": "tex"}


def text_files(cases, figures):
    yield "tables/latex/table6.tex", SENSITIVITY_TEX.encode()
    for table in tables(cases):
        for kind, body in exports(table).items():
            yield f"tables/{kind}/table{table.number}.{EXT[kind]}", body.encode()
    for fig in figures:
        yield f"figures/svg/figure{fig.number}.svg", fig.bytes()


def artifacts(cases):
    from .publication.render import pdf_bytes, png, preview, raster

    figures = drawings(cases)
    output = dict(text_files(cases, figures))
    small = []
    for fig in figures:
        pdf = pdf_bytes(fig)
        image = raster(pdf)
        output[f"figures/pdf/figure{fig.number}.pdf"] = pdf
        output[f"figures/png/figure{fig.number}.png"] = png(image)
        image.thumbnail((1200, 1200))
        small.append(image)
    output["figures/preview.png"] = preview(small)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare exports in memory without writing.")
    args = parser.parse_args()
    cases, counts = load()
    print("Validated six cases, twelve windows and published comparisons", counts)
    output = artifacts(cases)
    if args.check:
        changed = [p for p, b in output.items() if not (ROOT / p).is_file()
                   or (ROOT / p).read_bytes() != b]
        if changed:
            raise SystemExit("Missing or different exports: " + ", ".join(changed))
        print(f"All {len(output)} exports match byte for byte.")
    else:
        for path, content in output.items():
            dest = ROOT / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(content)
        print(f"Wrote {len(output)} exports from tracked aggregates.")


if __name__ == "__main__":
    main()
