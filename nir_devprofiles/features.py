"""Pure descriptive features from already collected public commit metadata."""
from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timezone


def build_developer_features(records: list[dict]) -> tuple[list[dict], dict]:
    """Aggregate activity without producing inferred expertise labels.

    Each output row describes activity *in the selected sample*, not general
    ability or professional level. Null-account and Bot commits are excluded.
    """
    grouped: dict[tuple[str, str], dict] = defaultdict(
        lambda: {"commits": set(), "days": set(), "merge_shas": set()}
    )
    excluded_unknown, excluded_bot, excluded_bad_date = 0, 0, 0
    for record in records:
        login = record.get("author_login")
        if not login:
            excluded_unknown += 1
            continue
        if record.get("author_type") == "Bot" or login.endswith("[bot]"):
            excluded_bot += 1
            continue
        raw_date = record.get("authored_at")
        try:
            date = datetime.fromisoformat(raw_date.replace("Z", "+00:00"))
            if date.tzinfo is None:
                raise ValueError("Timezone required")
            day = date.astimezone(timezone.utc).date().isoformat()
        except (AttributeError, ValueError):
            excluded_bad_date += 1
            continue
        sha = record.get("sha")
        if not sha:
            continue
        group = grouped[(record["repo"], login)]
        group["commits"].add(sha)
        group["days"].add(day)
        if record.get("is_merge"):
            group["merge_shas"].add(sha)
    output = [
        {
            "repo": repo, "author_login": login,
            "observed_commit_count": len(value["commits"]),
            "observed_active_days": len(value["days"]),
            "observed_merge_commit_count": len(value["merge_shas"]),
        }
        for (repo, login), value in sorted(grouped.items())
    ]
    audit = {
        "input_records": len(records),
        "contributors_output": len(output),
        "excluded_unknown_account": excluded_unknown,
        "excluded_bot": excluded_bot,
        "excluded_unparseable_date": excluded_bad_date,
    }
    return output, audit
