"""Enforce the tagged-source-only GitHub release contract."""

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument(
        "--directory", type=Path, help="dedicated upload staging directory"
    )
    source.add_argument(
        "--assets",
        type=json.loads,
        help="complete JSON list of GitHub attachment names",
    )
    args = parser.parse_args()
    names = args.assets
    if args.directory is not None:
        if not args.directory.is_dir() or args.directory.is_symlink():
            parser.error("expected a staging directory")
        names = [p.name for p in args.directory.iterdir()]
    if names != []:
        parser.error(f"source releases allow no uploaded files, received {names!r}")
    print("No uploaded assets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
