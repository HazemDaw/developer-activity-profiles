"""Generate two offline v2 fixtures for the README's Stage 4A replay."""
from datetime import datetime, timedelta, timezone
from pathlib import Path

from nir_devprofiles.__main__ import DATA_DIR, data_path, write_snapshot
from nir_devprofiles.github_api import collect_commit_records, utc_text


def write_windows(directory: Path) -> None:
    # Each tuple is (invented account, C, D, M). All commits and IDs are synthetic.
    windows = [
        [(1, 1, 1, 0), (2, 2, 2, 0), (3, 3, 1, 1), (4, 4, 2, 1), (5, 5, 3, 2)],
        [(2, 2, 1, 0), (4, 8, 4, 1), (6, 10, 2, 2), (7, 12, 6, 1), (8, 14, 7, 3)],
    ]
    write_synthetic_pair(directory, windows)


def write_synthetic_pair(directory: Path, windows) -> None:
    """Create short synthetic snapshots through the injected, offline collector."""
    start = datetime(2000, 1, 3, tzinfo=timezone.utc)
    commit_number = 0
    for number, accounts in enumerate(windows, start=1):
        end = start + timedelta(days=7)
        items = []
        for author, count, days, merges in accounts:
            for index in range(count):
                commit_number += 1
                date = utc_text(start + timedelta(days=index % days))
                items.append({
                    "sha": f"{commit_number:040x}",
                    "author": {"id": author, "type": "User", "login": f"fixture-{number}-{author}"},
                    "commit": {"author": {"date": date}, "committer": {"date": date}},
                    "parents": [{}] * (2 if index < merges else 1),
                })
        # The collector consumes a repository metadata response and one short page.
        replies = iter([{"id": 1, "default_branch": "main", "private": False}, items])
        records, manifest = collect_commit_records(
            "synthetic/fixture", utc_text(start), utc_text(end),
            pinned_sha="f" * 40, fetch=lambda url: next(replies), max_pages=1,
        )
        manifest["data_kind"] = "synthetic"
        path = data_path(directory / f"w{number}.jsonl", ".jsonl")
        write_snapshot(path, records, manifest)
        start = end


if __name__ == "__main__":
    write_windows(DATA_DIR / "stage4a-synthetic")
