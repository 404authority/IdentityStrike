"""Command-line interface for reproducible IdentityStrike processing."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .correlation import correlate_events
from .enrichment import enrich_correlations
from .events import normalise_event, validate_event
from .io import read_jsonl, write_jsonl


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="identitystrike", description="IdentityStrike research data tooling")
    sub = parser.add_subparsers(dest="command", required=True)

    validate = sub.add_parser("validate-events", help="validate and normalise event JSONL")
    validate.add_argument("input")
    validate.add_argument("--output")

    correlate = sub.add_parser("correlate", help="correlate events using shared identity keys")
    correlate.add_argument("input")
    correlate.add_argument("--output", required=True)
    correlate.add_argument("--window-seconds", type=int, default=300)

    enrich = sub.add_parser("enrich", help="enrich correlation JSONL with a directory snapshot")
    enrich.add_argument("--events", required=True)
    enrich.add_argument("--correlations", required=True)
    enrich.add_argument("--identities", required=True)
    enrich.add_argument("--relationships")
    enrich.add_argument("--snapshot-id", required=True)
    enrich.add_argument("--output", required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "validate-events":
            raw = read_jsonl(args.input)
            errors = [(index, validate_event(item)) for index, item in enumerate(raw, 1)]
            errors = [(index, messages) for index, messages in errors if messages]
            if errors:
                for index, messages in errors:
                    print(f"record {index}: " + "; ".join(messages), file=sys.stderr)
                return 1
            normalised = [normalise_event(item) for item in raw]
            if args.output:
                write_jsonl(args.output, normalised)
            print(f"Validated {len(normalised)} event record(s).")
            return 0

        if args.command == "correlate":
            result = correlate_events(read_jsonl(args.input), window_seconds=args.window_seconds)
            write_jsonl(args.output, result)
            print(f"Wrote {len(result)} correlation(s) to {args.output}.")
            return 0

        if args.command == "enrich":
            relationships = read_jsonl(args.relationships) if args.relationships else []
            result = enrich_correlations(
                read_jsonl(args.events), read_jsonl(args.correlations),
                read_jsonl(args.identities), relationships,
                directory_snapshot_id=args.snapshot_id,
            )
            write_jsonl(args.output, result)
            print(f"Wrote {len(result)} enrichment record(s) to {args.output}.")
            return 0
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
