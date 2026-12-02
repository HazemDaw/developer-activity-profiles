"""Bounded, pinned collection of public GitHub commit metadata."""
from __future__ import annotations

import json
import os
import re
from datetime import datetime, timedelta, timezone
from http.client import HTTPException
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API_VERSION = "2022-11-28"
SHA = re.compile(r"[0-9a-fA-F]{40}")
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")


class GitHubAPIError(RuntimeError):
    """A safe error message containing no headers or response bodies."""


def utc_instant(value: str) -> datetime:
    if not isinstance(value, str):
        raise ValueError("Expected an ISO-8601 timestamp")
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        raise ValueError("Date must include a timezone")
    return dt.astimezone(timezone.utc)


def utc_text(dt: datetime) -> str:
    return dt.isoformat().replace("+00:00", "Z")


def iso_utc(value: str) -> str:
    return utc_text(utc_instant(value))


def query_bounds(start: datetime, end: datetime) -> dict[str, str]:
    """Actual second-resolution API bounds used by v2, including boundary padding."""
    return {
        "since": utc_text((start - timedelta(seconds=1)).replace(microsecond=0)),
        "until": utc_text((end + timedelta(seconds=1)).replace(microsecond=0)),
    }


def fetch_json(url: str) -> dict | list:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "itmo-nir-collector",
        "X-GitHub-Api-Version": API_VERSION,
    }
    request = Request(url, headers=headers)
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        request.add_unredirected_header("Authorization", f"Bearer {token}")
    try:
        with urlopen(request, timeout=30) as response:
            return json.load(response)
    except HTTPError as exc:
        raise GitHubAPIError(f"GitHub returned HTTP {exc.code}") from None
    except (URLError, OSError, HTTPException, ValueError) as exc:
        reason = getattr(exc, "reason", exc)
        raise GitHubAPIError(f"GitHub request failed ({type(reason).__name__})") from None


def positive_id(value) -> bool:
    return type(value) is int and value > 0


def classify_commit(item, repo_id, seen, start, end):
    """Return one mutually exclusive audit category and an optional minimized row."""
    if not isinstance(item, dict):
        return "invalid_record", None
    sha = item.get("sha")
    if not sha:
        return "missing_sha", None
    if not isinstance(sha, str) or not SHA.fullmatch(sha):
        return "invalid_record", None
    sha = sha.lower()
    key = (repo_id, sha)
    if key in seen:
        return "duplicate", None
    seen.add(key)

    commit = item.get("commit")
    if not isinstance(commit, dict):
        return "invalid_date", None
    committer = commit.get("committer")
    try:
        committed = utc_instant(committer.get("date") if isinstance(committer, dict) else None)
    except (ValueError, OverflowError):
        return "invalid_date", None
    if not start <= committed < end:
        return "out_of_window", None

    author = item.get("author")
    if not isinstance(author, dict) or not positive_id(author.get("id")):
        return "unlinked_author", None
    account_type = author.get("type")
    login = author.get("login")
    if account_type == "Bot" or (isinstance(login, str) and login.casefold().endswith("[bot]")):
        return "bot", None

    parents = item.get("parents")
    if not isinstance(parents, list):
        return "invalid_record", None
    git_author = commit.get("author")
    try:
        authored = iso_utc(git_author.get("date") if isinstance(git_author, dict) else None)
    except (ValueError, OverflowError):
        authored = None  # Eligibility depends only on the committer clock.
    return "retained", {
        "repo_id": repo_id, "sha": sha, "author_id": author["id"],
        "author_type": account_type if account_type in ("User", "Organization") else None,
        "authored_at": authored, "committed_at": utc_text(committed), "parent_count": len(parents),
    }


def collect_commit_records(
    repo: str, since: str, until: str, max_pages: int = 2, *,
    pinned_sha: str, fetch=None, per_page: int = 100,
) -> tuple[list[dict], dict]:
    """Return the minimized records and coverage audit, including on a failed page."""
    if not REPO.fullmatch(repo) or any(p in (".", "..") for p in repo.split("/")):
        raise ValueError("Repository must look like owner/repo")
    if not SHA.fullmatch(pinned_sha):
        raise ValueError("--sha must be a full 40-digit hexadecimal commit SHA")
    start, end = utc_instant(since), utc_instant(until)
    if start >= end:
        raise ValueError("since must be earlier than until")
    if not (1 <= max_pages <= 100 and 1 <= per_page <= 100):
        raise ValueError("Page size and page limit must be between 1 and 100")
    fetch = fetch or fetch_json
    endpoint = f"https://api.github.com/repos/{repo}"
    query = {
        "sha": pinned_sha.lower(),
        **query_bounds(start, end),
        "per_page": per_page,
    }
    counts = dict.fromkeys(("missing_sha", "duplicate", "invalid_date", "out_of_window",
                            "unlinked_author", "bot", "invalid_record", "retained"), 0)
    manifest = {
        "schema_version": 2, "repo": repo, "repo_id": None, "default_branch_at_retrieval": None,
        "repository_endpoint": endpoint, "commits_endpoint": endpoint + "/commits",
        "api_version": API_VERSION, "query": query, "start_utc": utc_text(start), "end_utc": utc_text(end),
        "retrieved_at": utc_text(datetime.now(timezone.utc)), "page_limit": max_pages,
        "pages_fetched": 0, "received": 0, "counts": counts, "coverage": "failed",
        "retained_unknown_type": 0, "retained_missing_author_date": 0,
    }
    seen = set()
    records = []
    try:
        metadata = fetch(endpoint)
        if (not isinstance(metadata, dict) or not positive_id(metadata.get("id"))
                or not isinstance(metadata.get("default_branch"), str)):
            raise GitHubAPIError("Repository identity unavailable")
        if metadata.get("private") is not False:
            raise GitHubAPIError("Expected a public repository")
        manifest.update(repo_id=metadata["id"], default_branch_at_retrieval=metadata["default_branch"])
        for page in range(1, max_pages + 1):
            params = urlencode({**query, "page": page})
            items = fetch(f"{endpoint}/commits?{params}")
            if not isinstance(items, list):
                raise GitHubAPIError("Expected a commit page")
            manifest["pages_fetched"] += 1
            manifest["received"] += len(items)
            for item in items:
                category, record = classify_commit(item, metadata["id"], seen, start, end)
                counts[category] += 1
                if record is not None:
                    records.append(record)
                    manifest["retained_unknown_type"] += record["author_type"] is None
                    manifest["retained_missing_author_date"] += record["authored_at"] is None
            if counts["invalid_record"] or len(items) > per_page:
                raise GitHubAPIError("Unexpected commit response structure")
            if len(items) < per_page:
                manifest["coverage"] = "complete"
                break
        else:
            manifest["coverage"] = "possibly_truncated"
    except GitHubAPIError as exc:
        manifest["error"] = str(exc)
    return records, manifest
