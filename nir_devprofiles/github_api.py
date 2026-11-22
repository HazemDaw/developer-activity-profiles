"""Minimal GitHub REST client, with bounded pagination and safe error messages."""
from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from typing import Callable
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


class GitHubAPIError(RuntimeError):
    """Failure to fetch public GitHub data."""


def iso_utc(value: str) -> str:
    """Validate an ISO-8601 instant with explicit timezone, return UTC Z form."""
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("Date must be ISO-8601 with timezone") from exc
    if dt.tzinfo is None:
        raise ValueError("Date must include a timezone, e.g. 2026-01-01T00:00:00Z")
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def fetch_json(url: str) -> list[dict]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "itmo-nir-profiling-research/0.1",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = Request(url, headers=headers)
    try:
        with urlopen(request, timeout=30) as response:
            result = json.load(response)
    except HTTPError as exc:
        # Do not print headers, token values, or returned error-body content.
        raise GitHubAPIError(f"GitHub API returned HTTP {exc.code}; check repository, rate limit or token permissions") from None
    except (URLError, TimeoutError, ValueError) as exc:
        raise GitHubAPIError(f"GitHub API request failed ({type(exc).__name__})") from None
    if not isinstance(result, list):
        raise GitHubAPIError("Expected a list from GitHub commits API")
    return result


def collect_commit_records(
    repo: str, since: str, until: str, max_pages: int = 2,
    fetch: Callable[[str], list[dict]] = fetch_json,
    per_page: int = 100,
) -> tuple[list[dict], dict]:
    """Return minimally selected, public commit fields and retrieval metadata.

    This endpoint may omit commits outside a paginated result window. It is not
    a reliable count of *all* developer activity. Avoid calling it ground truth.
    """
    parts = repo.split("/")
    if len(parts) != 2 or not all(parts) or not all(c.isalnum() or c in "._-" for p in parts for c in p):
        raise ValueError("Repository must look like owner/repo")
    since, until = iso_utc(since), iso_utc(until)
    if since >= until:
        raise ValueError("since must be earlier than until")
    if not (1 <= max_pages <= 100):
        raise ValueError("max_pages must be between 1 and 100")
    if not (1 <= per_page <= 100):
        raise ValueError("per_page must be between 1 and 100")

    records: list[dict] = []
    seen_sha: set[str] = set()
    pages_fetched = 0
    full_last_page = False
    for page in range(1, max_pages + 1):
        query = urlencode({"since": since, "until": until, "per_page": per_page, "page": page})
        url = f"https://api.github.com/repos/{parts[0]}/{parts[1]}/commits?{query}"
        items = fetch(url)
        if not isinstance(items, list):
            raise GitHubAPIError("Expected list of commits")
        pages_fetched += 1
        full_last_page = len(items) == per_page
        for item in items:
            sha = item.get("sha")
            if not sha or sha in seen_sha:
                continue
            seen_sha.add(sha)
            author = item.get("author") or {}
            detail = (item.get("commit") or {}).get("author") or {}
            records.append({
                "repo": repo,
                "sha": sha,
                "author_login": author.get("login"),
                "author_type": author.get("type"),
                "authored_at": detail.get("date"),
                "is_merge": len(item.get("parents") or []) > 1,
            })
        if len(items) < per_page:
            break
    manifest = {
        "source": "GitHub REST /repos/{owner}/{repo}/commits",
        "repo": repo, "since": since, "until": until,
        "retrieved_at": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "pages_fetched": pages_fetched, "page_limit": max_pages,
        "per_page": per_page, "records": len(records),
        "possibly_truncated": full_last_page and pages_fetched == max_pages,
        "caveats": ["Only commits reachable via API; attributed GitHub users only", "Not a measure of skill or expertise"],
    }
    return records, manifest
