"""CLI for bounded commit collection and descriptive features."""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys

from .features import FEATURE_FIELDS, build_developer_features
from .github_api import collect_commit_records

PROJECT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT / "data"


def data_path(path: Path, suffix: str) -> Path:
    path = path.resolve()
    if not path.is_relative_to(DATA_DIR.resolve()) or path.suffix != suffix:
        raise ValueError(f"Use a {suffix} file inside the project's ignored data/ directory")
    return path


def write_artifacts(path: Path, content: bytes, sidecar: Path, metadata: dict) -> None:
    """Reserve a fresh data filename and write its completion metadata last."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if sidecar.exists() or sidecar.is_symlink():
        raise FileExistsError("Sidecar already exists. Choose a fresh output name.")
    with path.open("xb") as handle:
        handle.write(content)
    with sidecar.open("x", encoding="utf-8") as handle:
        json.dump(metadata, handle, indent=2, sort_keys=True)
        handle.write("\n")


def collector_revision() -> str | None:
    try:
        # A dirty suffix distinguishes local implementation changes from the commit.
        return subprocess.check_output(
            ["git", "describe", "--always", "--abbrev=40", "--dirty", "--match", ""],
            cwd=PROJECT, text=True, stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def read_snapshot(path: Path) -> tuple[list[dict], dict]:
    manifest_path = data_path(path.with_suffix(".manifest.json"), ".json")
    if not manifest_path.is_file():
        raise ValueError("Missing v2 manifest. Legacy files require recollection with --sha.")
    manifest = json.loads(manifest_path.read_bytes())
    if manifest.get("schema_version") != 2 or manifest.get("coverage") != "complete":
        raise ValueError("Features require a complete v2 snapshot")
    content = path.read_bytes()
    if hashlib.sha256(content).hexdigest() != manifest["snapshot_sha256"]:
        raise ValueError("Snapshot checksum differs from manifest")
    records = [json.loads(line) for line in content.splitlines() if line]
    counts = manifest["counts"]
    if len(records) != counts["retained"] or sum(counts.values()) != manifest["received"]:
        raise ValueError("Manifest counts do not reconcile")
    return records, manifest


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="ITMO NIR public commit metadata preflight")
    commands = parser.add_subparsers(dest="command", required=True)
    collect = commands.add_parser("collect", help="Download one bounded, pinned public commit window")
    collect.add_argument("--repo", required=True, help="owner/repo")
    collect.add_argument("--sha", required=True, help="Immutable 40-hex branch-tip SHA")
    collect.add_argument("--since", required=True, help="Inclusive ISO-8601 instant with timezone")
    collect.add_argument("--until", required=True, help="Exclusive ISO-8601 instant with timezone")
    collect.add_argument("--max-pages", type=int, default=2)
    collect.add_argument("--per-page", type=int, default=100)
    collect.add_argument("--out", type=Path, required=True)
    feats = commands.add_parser("features", help="Aggregate one complete v2 snapshot")
    feats.add_argument("--input", type=Path, required=True)
    feats.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)

    try:
        if args.command == "collect":
            path = data_path(args.out, ".jsonl")
            records, manifest = collect_commit_records(
                args.repo, args.since, args.until, args.max_pages,
                pinned_sha=args.sha, per_page=args.per_page,
            )
            content = "".join(json.dumps(row, sort_keys=True) + "\n" for row in records).encode()
            manifest["snapshot_sha256"] = hashlib.sha256(content).hexdigest()
            manifest["collector_revision"] = collector_revision()
            write_artifacts(path, content, path.with_suffix(".manifest.json"), manifest)
            print(f"Coverage {manifest['coverage']}, received {manifest['received']}, retained {len(records)}")
            if manifest["coverage"] != "complete":
                print(manifest.get("error", "Full page at page limit"), file=sys.stderr)
                return 1
        else:
            path = data_path(args.out, ".csv")
            records, manifest = read_snapshot(data_path(args.input, ".jsonl"))
            output, audit = build_developer_features(records)
            buffer = io.StringIO(newline="")
            writer = csv.DictWriter(buffer, fieldnames=FEATURE_FIELDS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(output)
            content = buffer.getvalue().encode()
            audit.update(snapshot_sha256=manifest["snapshot_sha256"],
                         features_sha256=hashlib.sha256(content).hexdigest())
            write_artifacts(path, content, path.with_suffix(".audit.json"), audit)
            print(f"Saved {len(output)} account rows")
    except (OSError, ValueError, OverflowError, KeyError) as exc:
        parser.exit(1, f"Error: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
