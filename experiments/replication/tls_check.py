"""One fixed non-study quota check using the same client as capture. No retries."""
import argparse
import json
import sys

from nir_devprofiles.github_api import GitHubAPIError
from .transport import Client, github_get, recovery_get

ENDPOINT = "https://api.github.com/rate_limit"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--profile", choices=("system", "git-windows"), required=True)
    profile = parser.parse_args(argv).profile
    client = Client(recovery_get if profile == "git-windows" else github_get)
    events = []
    output = {"profile": profile}
    try:
        body = client.request(ENDPOINT, events, 1)
        core = body["resources"]["core"]
        if type(core["limit"]) is not int or core["limit"] <= 60:
            output["error"] = "Authenticated quota unconfirmed"
        elif client.not_before or events[0]["remaining"] is None:
            output["error"] = "Check quota and timing before another request"
    except GitHubAPIError:
        output["error"] = events[0]["error"]
    except (KeyError, TypeError):
        output["error"] = "Unrecognized quota response"
    output.update({k: events[0][k] for k in ("status", "tls") if k in events[0]})
    print(json.dumps(output, sort_keys=True))
    return int("error" in output)


if __name__ == "__main__":
    sys.exit(main())
