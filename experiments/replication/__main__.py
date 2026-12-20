"""E1.0 driver. Synthetic and replay modes have no network fallback."""
import argparse
import sys

from .acquire import capture
from .config import private_path, provenance
from .history import fetch_history, observe_head
from .recovery import prepare
from .replay import replay
from .synthetic import Synthetic
from .transport import Client, recovery_get


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    for mode in ("synthetic", "capture", "replay"):
        sub = modes.add_parser(mode, allow_abbrev=False)
        sub.add_argument("archive", help="Fresh archive name under ignored data/extended-e1/")
        if mode == "capture":
            sub.add_argument("--collection-authorized", action="store_true", required=True,
                             help="Only after separate student authorization for real data collection")
            sub.add_argument("--recovery-authorized", action="store_true", required=True,
                             help="Only after approval of the one-shot E1.0-R1 amendment")
        if mode == "replay":
            sub.add_argument("output", help="Fresh private output name")
            sub.add_argument("--synthetic", action="store_true")

    args = parser.parse_args(argv)
    path = private_path(args.archive)
    command = ["python", "-m", "experiments.replication", args.mode, args.archive]
    if args.mode == "capture":
        source = provenance(command + ["--collection-authorized", "--recovery-authorized"])
        recovery = prepare(path, source)
        run = capture(path, Client(recovery_get), observe_head, fetch_history, source,
                      synthetic=False, recovery=recovery)
        print("New REST requests", run["requests"], "cumulative", run["requests"] + recovery["prior_requests"],
              "capture exit", run["exit_code"])
        return run["exit_code"]
    if args.mode == "synthetic":
        source = provenance(command)
        fixture = Synthetic()
        archive, output = path / "capture", path / "replay"
        path.mkdir(parents=True, exist_ok=False)
        capture(archive, Client(fixture.send), fixture.observe, fixture.history, source, synthetic=True)
        result = replay(archive, output, source, synthetic=True)
    else:
        source = provenance(command + [args.output] + (["--synthetic"] if args.synthetic else []))
        archive = path / "capture" if args.synthetic else path
        result = replay(archive, private_path(args.output), source, synthetic=args.synthetic)
    print("Both offline passes matched. Aggregate SHA-256", result["aggregate_sha256"])
    return result["exit_code"]


if __name__ == "__main__":
    sys.exit(main())
