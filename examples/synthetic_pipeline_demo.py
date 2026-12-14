"""Run a read-only synthetic walkthrough of the IdentityStrike processing modules."""
from __future__ import annotations

import json
from pathlib import Path

from identitystrike.correlation import correlate_events
from identitystrike.enrichment import enrich_correlations
from identitystrike.events import normalise_event
from identitystrike.graph import find_membership_paths
from identitystrike.io import read_jsonl


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    events = [
        normalise_event(item)
        for item in read_jsonl(ROOT / "data" / "examples" / "events.jsonl")
    ]
    identities = read_jsonl(ROOT / "data" / "examples" / "identities.jsonl")
    relationships = read_jsonl(ROOT / "data" / "examples" / "relationships.jsonl")

    correlations = correlate_events(events, window_seconds=300)
    enrichments = enrich_correlations(
        events,
        correlations,
        identities,
        relationships,
        directory_snapshot_id="synthetic-snapshot-001",
    )
    membership_paths = find_membership_paths(
        identities,
        relationships,
        target_group_ids=["group-domain-users"],
        max_depth=4,
    )

    print(json.dumps({
        "notice": "Synthetic demonstration only; these records are not experimental findings.",
        "event_records_loaded": len(events),
        "correlations_created": len(correlations),
        "enrichment_records_created": len(enrichments),
        "membership_chains_to_selected_group": membership_paths,
        "interpretation_boundary": (
            "Correlation is association, enrichment reflects a synthetic snapshot, "
            "and group membership is not proof of effective access."
        ),
    }, indent=2))


if __name__ == "__main__":
    main()
