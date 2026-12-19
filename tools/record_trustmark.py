"""Record the installed Adobe Git revision before running an experiment."""

import argparse
import json
import re
import subprocess
import sys
from importlib.metadata import PackageNotFoundError, distribution
from pathlib import Path
from urllib.parse import urlsplit


def provenance() -> dict[str, str | None]:
    """Use the installed commit, even when the requested branch has moved."""
    package = distribution("trustmark")
    source = json.loads(package.read_text("direct_url.json") or "{}")
    if not isinstance(source, dict):
        raise ValueError
    info = source.get("vcs_info")
    origin = source.get("url")
    if not isinstance(origin, str):
        raise ValueError
    url = urlsplit(origin)
    if (
        url.scheme != "https"
        or url.hostname != "github.com"
        or url.port not in (None, 443)
        or url.path.rstrip("/").removesuffix(".git").lower() != "/adobe/trustmark"
        or source.get("subdirectory") != "python"
        or not isinstance(info, dict)
        or info.get("vcs") != "git"
    ):
        raise ValueError

    commit = info.get("commit_id")
    revision = info.get("requested_revision")
    if not isinstance(commit, str) or not re.fullmatch("[0-9a-f]{40}", commit):
        raise ValueError
    if revision is not None and not isinstance(revision, str):
        raise ValueError
    return {
        "version": package.version,
        "commit_id": commit,
        "requested_revision": revision,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path, help="new JSON output file")
    parser.add_argument("script", nargs="?", help="Python experiment to run")
    parser.add_argument("args", nargs=argparse.REMAINDER, help="script arguments")
    args = parser.parse_args()
    try:
        data = provenance()
    except (PackageNotFoundError, OSError, ValueError):
        parser.error("cannot verify the installed Adobe TrustMark Git revision")
    try:
        with args.record.open("x", encoding="utf-8") as stream:
            json.dump(data, stream, indent=2)
            stream.write("\n")
    except OSError as exc:
        parser.error(f"cannot write experiment record: {exc}")

    if args.script is None:
        return 0
    return subprocess.run([sys.executable, args.script, *args.args]).returncode


if __name__ == "__main__":
    sys.exit(main())
