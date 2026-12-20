"""In-memory fixture with invented SHAs, timestamps, account IDs and a parent graph."""
from urllib.parse import parse_qs, urlsplit

from nir_devprofiles.github_api import utc_instant
from .config import CASES, PAGE_SIZE
from .transport import Response


def item(number, account, date, parents):
    return {"sha": f"{number:040x}", "author": {"id": account, "type": "User"},
            "commit": {"committer": {"date": date}}, "parents": [{"sha": p} for p in parents]}


class Fixture:
    def __init__(self, n=12, offset=0):
        self.rows = {"w1": [], "w2": []}
        self.lines = []
        number = offset
        previous = []
        for w, month in (("w1", 6), ("w2", 8)):
            for account in range(1, n + 3):
                repeats = 3 if n // 2 < account <= n else 1
                for day in range(1, repeats + 1):
                    number += 1
                    date = f"2026-{month:02}-{day:02}T00:00:00Z"
                    parents = previous[:2 if day == 3 else 1]
                    row = item(number, account, date, parents)
                    if account == n + 1:
                        row["author"]["type"] = "Bot"
                    if account == n + 2:
                        row["author"] = None
                    self.rows[w].append(row)
                    stamp = int(utc_instant(date).timestamp())
                    self.lines.append(" ".join([str(stamp), row["sha"], *parents]))
                    previous = [row["sha"], *previous[:1]]
        self.pin = previous[0]

    def page(self, url):
        query = parse_qs(urlsplit(url).query)
        if query["sha"] != [self.pin]:
            raise ValueError("Unexpected synthetic pin")
        window = "w1" if query["since"][0].startswith("2026-05") else "w2"
        start = (int(query["page"][0]) - 1) * PAGE_SIZE
        return self.rows[window][start:start + PAGE_SIZE]


def fake_metadata(case):
    return {"full_name": case.repo, "id": case.repo_id, "visibility": "public", "private": False,
            "fork": False, "archived": False, "default_branch": "main", "language": "Python",
            "license": {"spdx_id": case.license_id}, "description": case.purpose}


class Synthetic:
    def __init__(self):
        self.fixtures = {case: Fixture(n, i * 1000)
                         for i, (case, n) in enumerate(zip(CASES, (12, 10, 9, 1), strict=True))}

    def observe(self, case):
        return f"ref: refs/heads/main\tHEAD\n{self.fixtures[case].pin}\tHEAD\n"

    def history(self, case, pin):
        return reversed(self.fixtures[case].lines)

    def send(self, url):
        for case, fixture in self.fixtures.items():
            if url == case.endpoint:
                return Response(200, {}, fake_metadata(case))
            if url.startswith(case.endpoint + "/commits?"):
                return Response(200, {}, fixture.page(url))
        raise AssertionError("Unexpected synthetic request")
