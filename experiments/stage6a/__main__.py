"""Verify the frozen archive and write one fresh, aggregate-only offline replay."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from experiments.stage5b_validate import BOUNDS, CASES, read_tip, require, verify_window
from experiments.stage5c_verify import REPORTS, ROOT, SOURCE
from experiments.stage6a.sensitivity import WINDOWS, analyze
from nir_devprofiles.__main__ import data_path


PRIMARY_SHA256 = {
    "flask": "29490913744299049671f361a6e3d15f2d73751e3b1050a5c080c4bb098f3881",
    "pytest": "1343730d55374faf9c00630b4db2cd52746b6db48a48efee4fa8a7b011747e10",
}


def verify_inventory(root):
    """Resolve entries against actual files, never follow paths from a checksum list."""
    inventory = (root / "SHA256SUMS").read_bytes()
    files = {p.relative_to(root).as_posix(): p for p in root.rglob("*")
             if p.is_file() and p != root / "SHA256SUMS"}
    require(len(files) == 31, "Expected 31 original archive files")
    for line in inventory.decode("utf-8-sig").splitlines():
        digest, name = line.split(maxsplit=1)
        path = files.pop(name, None)
        require(path is not None and path.resolve().is_relative_to(root.resolve()),
                "Unexpected or duplicate archive entry")
        require(sha256(path.read_bytes()).hexdigest() == digest, "Archive checksum mismatch")
    require(not files, "Incomplete checksum list")
    return sha256(inventory).digest()


def load_case(case, source_hashes):
    repo = case["repo"]
    name = repo.split("/")[1]
    folder = ROOT / name
    tip = read_tip(folder, repo)
    require(all(case[k] == v for k, v in tip.items()), "Tip differs from Stage 5B")
    windows, seen = {}, set()
    for i, window in enumerate(WINDOWS):
        run = json.loads((folder / f"{window}.run.json").read_bytes())
        require(run["verified_revision"] == SOURCE and run["exit_code"] == 0
                and run["source_sha256"] == source_hashes, "Collection source mismatch")
        records, _, audit = verify_window(folder / f"{window}.jsonl", tip, BOUNDS[i], BOUNDS[i+1])
        require(all(case["windows"][window][k] == v for k, v in audit.items()),
                "Audit differs from Stage 5B")
        commits = {r["sha"].lower() for r in records}
        require(seen.isdisjoint(commits), "Overlapping windows")
        seen.update(commits)
        windows[window] = records
    published = (REPORTS / f"{name}.json").read_bytes().replace(b"\r\n", b"\n")
    require(sha256(published).hexdigest() == PRIMARY_SHA256[name], "Stage 5C report changed")
    return case["repo_id"], windows, json.loads(published)


def replay():
    inventory = verify_inventory(ROOT)
    # Git on Windows can materialize LF text as CRLF. Never normalize private files.
    hashes = {p.as_posix(): sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
              for p in Path("nir_devprofiles").glob("*.py")}
    release = json.loads((REPORTS.parent / "stage5b_v1.json").read_bytes())
    require(tuple(case["repo"] for case in release["cases"]) == CASES, "Unexpected case list")
    inputs = {case["repo"]: load_case(case, hashes) for case in release["cases"]}
    results = {repo: analyze(*args) for repo, args in inputs.items()}
    require(verify_inventory(ROOT) == inventory, "Archive changed during replay")
    return {"protocol": "1.0", "cases": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="Fresh data/stage6a/*.json path")
    target = data_path(parser.parse_args().out, ".json")
    require(target.parent == Path("data/stage6a").absolute(), "Use data/stage6a/ for replay")
    if target.exists():
        raise FileExistsError("Choose a fresh output name")
    content = (json.dumps(replay(), sort_keys=True, indent=2, allow_nan=False) + "\n").encode()
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as stream:
        stream.write(content)
    print("Verified both cases, aggregate SHA-256", sha256(content).hexdigest())


if __name__ == "__main__":
    main()
