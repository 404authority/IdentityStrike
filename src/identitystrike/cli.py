"""Command-line interface for reproducible IdentityStrike processing."""
from __future__ import annotations
import argparse
import json
import sys
from .correlation import correlate_events
from .enrichment import enrich_correlations
from .events import normalise_event, validate_event
from .graph import find_membership_paths
from .metrics import evaluate_findings
from .manifest import create_run_manifest, write_run_manifest
from .io import read_jsonl, write_json, write_jsonl
from .statistics import compare_conditions


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="identitystrike", description="IdentityStrike research data tooling")
    sub = parser.add_subparsers(dest="command", required=True)
    validate = sub.add_parser("validate-events", help="validate and normalise event JSONL")
    validate.add_argument("input"); validate.add_argument("--output")
    correlate = sub.add_parser("correlate", help="correlate events using shared identity keys")
    correlate.add_argument("input"); correlate.add_argument("--output", required=True)
    correlate.add_argument("--window-seconds", type=int, default=300)
    enrich = sub.add_parser("enrich", help="enrich correlations with a directory snapshot")
    enrich.add_argument("--events", required=True); enrich.add_argument("--correlations", required=True)
    enrich.add_argument("--identities", required=True); enrich.add_argument("--relationships")
    enrich.add_argument("--snapshot-id", required=True); enrich.add_argument("--output", required=True)
    paths = sub.add_parser("membership-paths", help="find membership chains to explicitly named groups")
    paths.add_argument("--identities", required=True); paths.add_argument("--relationships", required=True)
    paths.add_argument("--target-group-id", action="append", dest="target_group_id", required=True)
    paths.add_argument("--max-depth", type=int, default=8); paths.add_argument("--output", required=True)
    evaluate = sub.add_parser("evaluate", help="score binary predictions against independent ground truth")
    evaluate.add_argument("--predictions", required=True); evaluate.add_argument("--ground-truth", required=True)
    evaluate.add_argument("--output", required=True)
    compare = sub.add_parser("compare", help="compare A/B/C predictions with paired bootstrap confidence intervals")
    compare.add_argument("--ground-truth", required=True)
    compare.add_argument("--condition-a", required=True)
    compare.add_argument("--condition-b", required=True)
    compare.add_argument("--condition-c", required=True)
    compare.add_argument("--resamples", type=int, default=5000)
    compare.add_argument("--seed", type=int, default=2026)
    compare.add_argument("--confidence-level", type=float, default=0.95)
    compare.add_argument("--output", required=True)
    manifest = sub.add_parser("record-run", help="write a privacy-conscious experiment provenance manifest")
    manifest.add_argument("--condition", choices=["A", "B", "C"], required=True)
    manifest.add_argument("--artifact", action="append", default=[], metavar="ROLE=PATH", help="artifact to hash; repeat for multiple files")
    manifest.add_argument("--parameter", action="append", default=[], metavar="KEY=VALUE", help="record a run parameter; repeat as needed")
    manifest.add_argument("--notes", default="")
    manifest.add_argument("--output", required=True)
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
            if args.output: write_jsonl(args.output, normalised)
            print(f"Validated {len(normalised)} event record(s)."); return 0
        if args.command == "correlate":
            result = correlate_events(read_jsonl(args.input), window_seconds=args.window_seconds)
            write_jsonl(args.output, result); print(f"Wrote {len(result)} correlation(s)."); return 0
        if args.command == "enrich":
            relationships = read_jsonl(args.relationships) if args.relationships else []
            result = enrich_correlations(read_jsonl(args.events), read_jsonl(args.correlations),
                read_jsonl(args.identities), relationships, directory_snapshot_id=args.snapshot_id)
            write_jsonl(args.output, result); print(f"Wrote {len(result)} enrichment record(s)."); return 0
        if args.command == "membership-paths":
            result = find_membership_paths(read_jsonl(args.identities), read_jsonl(args.relationships),
                target_group_ids=args.target_group_id, max_depth=args.max_depth)
            write_jsonl(args.output, result); print(f"Wrote {len(result)} membership path(s)."); return 0
        if args.command == "evaluate":
            result = evaluate_findings(read_jsonl(args.predictions), read_jsonl(args.ground_truth))
            with open(args.output, "w", encoding="utf-8") as handle:
                json.dump(result, handle, indent=2); handle.write("\n")
            print(f"F1={result['f1']:.3f}; precision={result['precision']:.3f}; recall={result['recall']:.3f}")
            return 0
        if args.command == "compare":
            result = compare_conditions(
                read_jsonl(args.ground_truth),
                {
                    "A": read_jsonl(args.condition_a),
                    "B": read_jsonl(args.condition_b),
                    "C": read_jsonl(args.condition_c),
                },
                resamples=args.resamples, seed=args.seed, confidence_level=args.confidence_level,
            )
            with open(args.output, "w", encoding="utf-8", newline="\n") as handle:
                json.dump(result, handle, indent=2); handle.write("\n")
            print(f"Compared {result['sample_count']} scenarios across A/B/C using {result['resamples']} paired bootstrap resamples.")
            return 0
        if args.command == "record-run":
            result = create_run_manifest(condition=args.condition, artifacts=args.artifact,
                parameters=args.parameter, notes=args.notes)
            write_run_manifest(args.output, result)
            print(f"Wrote run manifest {result['run_id']} for condition {args.condition}.")
            return 0
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr); return 2
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
