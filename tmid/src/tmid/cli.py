"""Console entry point for TrustMarkID."""

import argparse
import json
import math
import sys
from collections.abc import Sequence
from dataclasses import asdict
from pathlib import Path

from . import operations as ops


def _strength(text: str) -> float:
    strength = float(text)
    if not math.isfinite(strength) or strength <= 0:
        raise argparse.ArgumentTypeError("strength must be finite and positive")
    return strength


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tmid",
        description="Work with short image identifiers.",
        allow_abbrev=False,
    )
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser(
        "check", help="classify a PNG or JPEG watermark", allow_abbrev=False
    )
    read = commands.add_parser(
        "read", help="read an ID from a PNG or JPEG", allow_abbrev=False
    )
    for command in (check, read):
        command.add_argument("image", type=Path)
        command.add_argument(
            "--stats",
            action="store_true",
            help="report the result, signal magnitudes and BCH correction use as JSON",
        )
    embed = commands.add_parser(
        "embed", allow_abbrev=False, help="embed an ID in a new PNG or JPEG"
    )
    embed.add_argument("image", type=Path)
    embed.add_argument("identifier")
    embed.add_argument(
        "--case-sensitive", action="store_true", help="preserve letter case"
    )
    embed.add_argument(
        "--keep-spaces", action="store_true", help="preserve internal spaces"
    )
    embed.add_argument("--keep-dashes", action="store_true", help="preserve hyphens")
    embed.add_argument("-o", dest="output", type=Path)
    embed.add_argument(
        "--dry-run",
        action="store_true",
        help="show the plan without reading or writing files",
    )
    embed.add_argument(
        "--strength",
        type=_strength,
        default=1.5,
        help="embedding strength (default 1.5)",
    )
    remove = commands.add_parser(
        "remove",
        allow_abbrev=False,
        help="attempt removal and inspect the saved copy",
        description="Attempt removal in a new PNG or JPEG. A detection in the saved copy returns status 1.",
    )
    remove.add_argument("image", type=Path)
    remove.add_argument(
        "-o", dest="output", type=Path, required=True, help="new image path"
    )
    return parser


def _printable(value: str | int) -> str:
    """Keep a stored identifier on one unambiguous, printable ASCII line."""
    return "".join(
        ch.replace("\\", "\\\\") if " " <= ch <= "~" else f"\\x{ord(ch):02X}"
        for ch in str(value)
    )


def _report_stats(image: Path, *, read: bool) -> int:
    result, scheme, stats = ops.inspect_with_stats(image)
    record: dict[str, object] = {
        "status": "compatible" if isinstance(result, ops.Identifier) else result.value,
        "scheme": scheme.name if scheme else None,
        "stats": asdict(stats),
    }
    if read:
        if isinstance(result, ops.Identifier):
            record.update(identifier=str(result.value), encoding=result.kind.name)
        else:
            record.update(identifier=None, encoding=None)
    print(json.dumps(record, allow_nan=False))
    return int(read and not isinstance(result, ops.Identifier))


def main(argv: Sequence[str] | None = None) -> int:
    """Print the command result and return its process exit status."""
    try:
        parser = _parser()
        args = parser.parse_args(argv)
        if args.command == "embed" and not args.dry_run and args.output is None:
            parser.error("embed requires -o OUTPUT unless using --dry-run")
    except SystemExit as exit_request:
        return int(exit_request.code or 0)

    try:
        if args.command in ("check", "read"):
            if args.stats:
                return _report_stats(args.image, read=args.command == "read")
            result = ops.inspect(args.image)
            if isinstance(result, ops.Identifier):
                print(
                    "compatible"
                    if args.command == "check"
                    else _printable(result.value)
                )
                return 0
            if args.command == "check":
                print(result.value)
                return 0
            print(result.value, file=sys.stderr)
            return 1
        if args.command == "remove":
            result = ops.remove(args.image, args.output)
            if result is ops.InspectionStatus.NOT_DETECTED:
                print("not-detected")
                return 0
            print("detected")
            return 1
        planned = ops.plan(
            args.identifier,
            case_sensitive=args.case_sensitive,
            keep_spaces=args.keep_spaces,
            keep_dashes=args.keep_dashes,
        )
        if not args.dry_run:
            ops.embed(args.image, args.output, planned, strength=args.strength)
            print("verified")
            return 0
        print(
            json.dumps(
                {
                    "identifier": str(planned.identifier.value),
                    "encoding": planned.identifier.kind.name,
                    "required_bits": planned.required_bits,
                    "scheme": planned.scheme.name,
                }
            )
        )
        return 0
    except ops.VerificationError as error:
        print(f"tmid: {error}", file=sys.stderr)
        return 1
    except ops.IdentifierError as error:
        print(f"tmid: {error}", file=sys.stderr)
        return 2
    except (ops.ImageError, ops.ModelError) as error:
        print(f"tmid: {error}", file=sys.stderr)
        return 3
