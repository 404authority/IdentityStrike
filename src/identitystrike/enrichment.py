"""Directory-snapshot enrichment with explicit match provenance."""
from __future__ import annotations

from typing import Any

from .events import normalise_event


def _unique_index(identities: list[dict[str, Any]], field: str) -> dict[str, dict[str, Any]]:
    index: dict[str, dict[str, Any]] = {}
    for item in identities:
        value = item.get(field)
        if not value:
            continue
        key = str(value).casefold()
        if key in index:
            raise ValueError(f"duplicate {field} in directory snapshot: {value}")
        index[key] = item
    return index


def enrich_correlations(
    events: list[dict[str, Any]],
    correlations: list[dict[str, Any]],
    identities: list[dict[str, Any]],
    relationships: list[dict[str, Any]] | None = None,
    *,
    directory_snapshot_id: str,
) -> list[dict[str, Any]]:
    if not isinstance(directory_snapshot_id, str) or not directory_snapshot_id.strip():
        raise ValueError("directory_snapshot_id is required")
    by_sid = _unique_index(identities, "object_sid")
    by_guid = _unique_index(identities, "object_guid")
    identity_ids = [item.get("identity_id") for item in identities if item.get("identity_id")]
    if any(not isinstance(identity_id, str) or not identity_id.strip() for identity_id in identity_ids):
        raise ValueError("identity_id values must be non-empty strings")
    if len(identity_ids) != len(set(identity_ids)):
        raise ValueError("identity_id values must be unique within a directory snapshot")
    by_account: dict[str, list[dict[str, Any]]] = {}
    for item in identities:
        name = item.get("account_name")
        if name:
            key = f"{str(item.get('domain') or '').casefold()}\\{str(name).casefold()}"
            by_account.setdefault(key, []).append(item)

    event_by_id: dict[str, dict[str, Any]] = {}
    for item in (normalise_event(record) for record in events):
        event_id = item.get("event_record_id")
        if not event_id:
            raise ValueError("every event must have a non-empty event_record_id")
        if event_id in event_by_id:
            raise ValueError(f"duplicate event_record_id: {event_id}")
        event_by_id[event_id] = item

    relationship_list = relationships or []
    output: list[dict[str, Any]] = []
    for correlation in correlations:
        matched: dict[str, tuple[dict[str, Any], str]] = {}
        for event_id in correlation.get("event_record_ids", []):
            event = event_by_id.get(event_id)
            if not event:
                continue
            references = [event.get("subject") or {}, event.get("target") or {}]
            references.extend(event.get("related_identities") or [])
            for ref in references:
                sid = ref.get("account_sid")
                guid = ref.get("object_guid")
                name = ref.get("account_name")
                if sid:
                    item = by_sid.get(str(sid).casefold())
                    if item is None:
                        continue
                    method = "sid"
                elif guid:
                    item = by_guid.get(str(guid).casefold())
                    if item is None:
                        continue
                    method = "object_guid"
                elif name:
                    key = f"{str(ref.get('domain') or '').casefold()}\\{str(name).casefold()}"
                    candidates = by_account.get(key, [])
                    if len(candidates) != 1:
                        continue
                    item = candidates[0]
                    method = "domain_qualified_account_name"
                else:
                    continue
                identity_id = item.get("identity_id") or item.get("object_guid") or item.get("object_sid")
                matched[str(identity_id)] = (item, method)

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
