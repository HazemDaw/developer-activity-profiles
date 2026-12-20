"""Fixed E1.0 study settings and private, write-once archive utilities."""
from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import re
import subprocess
import tomllib

from experiments.stage5b_validate import require

PROJECT = Path(__file__).resolve().parents[2]
ROOT = PROJECT / "data" / "extended-e1"
REVISION = "95b0fe3c269d107026da29501b7c6141444381df"
PROTOCOL_HASH = "384fa03286352f2826c50647ffe93900465b78aceae18fffbfe1b9f497ff1c50"
BOUNDS = ("2026-06-01T00:00:00Z", "2026-07-27T00:00:00Z", "2026-09-21T00:00:00Z")
WINDOWS = {"w1": BOUNDS[:2], "w2": BOUNDS[1:]}
PAGE_SIZE = PAGE_LIMIT = 100
ATTEMPTS = 2
CASE_LIMIT = ATTEMPTS * (1 + len(WINDOWS) * (1 + PAGE_LIMIT))


@dataclass(frozen=True)
class Case:
    repo: str
    repo_id: int
    purpose: str
    license_id: str = "BSD-3-Clause"

    @property
    def name(self):
        return self.repo.split("/")[1]

    @property
    def endpoint(self):
        return "https://api.github.com/repos/" + self.repo

    @property
    def remote(self):
        return "https://github.com/" + self.repo + ".git"


CASES = (
    Case("django/django", 4164482, "web framework"),
    Case("pandas-dev/pandas", 858127, "data analysis"),
    Case("numpy/numpy", 908607, "scientific computing", "NOASSERTION"),
    Case("scikit-learn/scikit-learn", 843222, "machine learning"),
)
REQUEST_LIMIT = len(CASES) * CASE_LIMIT
FAILED_CAPTURE = "e1-stage6b3-20261220"
RECOVERY_CAPTURE = "e1-stage6b3-r1"


def utc_now():
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def encode(value):
    return (json.dumps(value, sort_keys=True, allow_nan=False, separators=(",", ":")) + "\n").encode()


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(value if isinstance(value, bytes) else encode(value))


def read(path):
    return json.loads(path.read_bytes())


def inventory(root):
    result = {}
    for path in sorted(root.rglob("*")):
        require(not path.is_symlink() and path.resolve().is_relative_to(root.resolve()),
                "External archive entry")
        if path.is_file() and path != root / "checksums.json":
            result[path.relative_to(root).as_posix()] = sha256(path.read_bytes()).hexdigest()
    return result


def seal(root):
    save(root / "checksums.json", inventory(root))
    return sha256((root / "checksums.json").read_bytes()).hexdigest()


def verify(root, expected):
    index = (root / "checksums.json").read_bytes()
    require(sha256(index).hexdigest() == expected and inventory(root) == json.loads(index),
            "Private inventory mismatch")


def private_path(name):
    require(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}", name), "Use a fresh simple run name")
    path = ROOT / name
    require(path.resolve() == path, "Unexpected private path")
    return path


def provenance(command):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=PROJECT, text=True).strip()

    def digest(path):
        return sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()

    require(digest(PROJECT / "docs/extended_empirical_study_design.md") == PROTOCOL_HASH,
            "E1.0 protocol mismatch")
    packages = tomllib.loads((PROJECT / "pyproject.toml").read_text("utf8"))["project"]["dependencies"]
    versions = {name: version(name) for name, _ in (p.split("==") for p in packages)}
    require(all(f"{k}=={v}" in packages for k, v in versions.items()), "Dependency pins differ")
    paths = [PROJECT / "pyproject.toml", *PROJECT.glob("nir_devprofiles/*.py"),
             *PROJECT.glob("experiments/**/*.py")]
    return {"protocol": "E1.0", "reviewed_revision": REVISION, "protocol_sha256": PROTOCOL_HASH,
            "code_revision": git("rev-parse", "HEAD"), "dirty": bool(git("status", "--porcelain")),
            "source_sha256": {p.relative_to(PROJECT).as_posix(): digest(p) for p in paths},
            "python": platform.python_version(), "dependencies": versions, "command": command}
