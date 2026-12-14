"""Directory-snapshot enrichment with explicit match provenance."""
from __future__ import annotations

from typing import Any


def enrich_correlations(
    events: list[dict[str, Any]],
    correlations: list[dict[str, Any]],
    identities: list[dict[str, Any]],
    relationships: list[dict[str, Any]] | None = None,
    *,
    directory_snapshot_id: str,
) -> list[dict[str, Any]]:
    if not directory_snapshot_id.strip():
        raise ValueError("directory_snapshot_id is required")
    by_sid = {str(item["object_sid"]).casefold(): item for item in identities if item.get("object_sid")}
    by_guid = {str(item["object_guid"]).casefold(): item for item in identities if item.get("object_guid")}
    by_account: dict[str, list[dict[str, Any]]] = {}
    for item in identities:
        name = item.get("account_name")
        if name:
            key = f"{str(item.get('domain') or '').casefold()}\\{str(name).casefold()}"
            by_account.setdefault(key, []).append(item)

    event_by_id = {item["event_record_id"]: item for item in events}
    relationship_list = relationships or []
    output: list[dict[str, Any]] = []
    for correlation in correlations:
        matched: dict[str, tuple[dict[str, Any], str]] = {}
        for event_id in correlation.get("event_record_ids", []):
            event = event_by_id.get(event_id)
            if not event:
                continue
            for section in ("subject", "target"):
                ref = event.get(section) or {}
                sid = ref.get("account_sid")
                if sid and str(sid).casefold() in by_sid:
                    item = by_sid[str(sid).casefold()]
                    matched[item.get("identity_id", item.get("object_guid", str(sid)))] = (item, "sid")
                    continue
                guid = ref.get("object_guid")
                if guid and str(guid).casefold() in by_guid:
                    item = by_guid[str(guid).casefold()]
                    matched[item.get("identity_id", item.get("object_guid", str(guid)))] = (item, "object_guid")
                    continue
                name = ref.get("account_name")
                if name:
                    key = f"{str(ref.get('domain') or '').casefold()}\\{str(name).casefold()}"
                    candidates = by_account.get(key, [])
                    if len(candidates) == 1:
                        item = candidates[0]
                        matched[item.get("identity_id", item.get("object_guid", key))] = (item, "domain_qualified_account_name")

        identity_refs = []
        for identity_id, (item, method) in sorted(matched.items()):
            identity_refs.append({
                "identity_id": identity_id,
                "account_name": item.get("account_name"),
                "object_type": item.get("object_type"),
                "enabled": item.get("enabled"),
                "match_method": method,
                "object_sid": item.get("object_sid"),
                "object_guid": item.get("object_guid"),
            })
        relevant_relationships = [
            relation for relation in relationship_list
            if relation.get("source_identity_id") in matched or relation.get("target_identity_id") in matched
        ]
        output.append({
            "enrichment_id": f"enrich-{len(output) + 1:06d}",
            "correlation_id": correlation["correlation_id"],
            "directory_snapshot_id": directory_snapshot_id,
            "identity_references": identity_refs,
            "relationship_references": relevant_relationships,
            "limitations": [
                "Directory enrichment reflects the supplied snapshot, not necessarily directory state at event time.",
                "A matched identity or directory relationship does not prove that the identity performed the recorded activity."
            ],
        })
    return output
