"""Command line for TrustMarkID."""

import argparse
from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="tmid", description="Work with short image identifiers."
    )
    parser.parse_args(argv)
    parser.print_help()
    return 0
