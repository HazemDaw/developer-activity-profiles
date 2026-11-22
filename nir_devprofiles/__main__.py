"""CLI for collection and feature extraction (no model claims)."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from .features import build_developer_features
from .github_api import GitHubAPIError, collect_commit_records


def write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="ITMO НИР starter: observed GitHub activity, not expertise inference")
    commands = parser.add_subparsers(dest="command", required=True)
    collect = commands.add_parser("collect", help="Download bounded public commit metadata")
    collect.add_argument("--repo", required=True, help="owner/repo")
    collect.add_argument("--since", required=True, help="ISO-8601 with timezone")
    collect.add_argument("--until", required=True, help="ISO-8601 with timezone")
    collect.add_argument("--max-pages", type=int, default=2)
    collect.add_argument("--out", type=Path, required=True)
    feats = commands.add_parser("features", help="Aggregate descriptive features")
    feats.add_argument("--input", type=Path, required=True)
    feats.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    try:
        if args.command == "collect":
            records, manifest = collect_commit_records(args.repo, args.since, args.until, args.max_pages)
            args.out.parent.mkdir(parents=True, exist_ok=True)
            with args.out.open("w", encoding="utf-8") as handle:
                for row in records:
                    handle.write(json.dumps(row, sort_keys=True) + "\n")
            manifest_path = args.out.with_suffix(".manifest.json")
            write_json(manifest_path, manifest)
            print(f"Saved {len(records)} records to {args.out}. Manifest: {manifest_path}")
            if manifest["possibly_truncated"]:
                print("WARNING: Page cap reached on a full page. Sample might be truncated.")
        elif args.command == "features":
            with args.input.open("r", encoding="utf-8") as handle:
                records = [json.loads(line) for line in handle if line.strip()]
            output, audit = build_developer_features(records)
            args.out.parent.mkdir(parents=True, exist_ok=True)
            with args.out.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=[
                    "repo", "author_login", "observed_commit_count", "observed_active_days", "observed_merge_commit_count"
                ])
                writer.writeheader()
                writer.writerows(output)
            write_json(args.out.with_suffix(".audit.json"), audit)
            print(f"Saved {len(output)} descriptive contributor rows to {args.out}")
    except (ValueError, GitHubAPIError, OSError, json.JSONDecodeError) as exc:
        parser.exit(1, f"Error: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
