"""Transparent, explainable event correlation for controlled research datasets."""
from __future__ import annotations

from datetime import timedelta
from typing import Any

from .events import normalise_event, parse_timestamp


def _identity_keys(event: dict[str, Any]) -> set[tuple[str, str]]:
    keys: set[tuple[str, str]] = set()
    references = [event.get("subject") or {}, event.get("target") or {}]
    references.extend(event.get("related_identities") or [])
    for identity in references:
        sid = identity.get("account_sid")
        if sid:
            keys.add(("sid", str(sid).casefold()))
        name, domain = identity.get("account_name"), identity.get("domain")
        if name:
            keys.add(("account", f"{str(domain or '').casefold()}\\{str(name).casefold()}"))
    return keys


def correlate_events(
    events: list[dict[str, Any]], *, window_seconds: int = 300, min_shared_events: int = 2
) -> list[dict[str, Any]]:
    """Group events sharing an explicit identity key within a bounded time window.

    This is an investigative association, not a causal or maliciousness judgement.
    """
    if window_seconds < 0:
        raise ValueError("window_seconds must be >= 0")
    if min_shared_events < 2:
        raise ValueError("min_shared_events must be >= 2")
    normalised = [normalise_event(event) for event in events]
    record_ids = [item["event_record_id"] for item in normalised]
    if len(record_ids) != len(set(record_ids)):
        raise ValueError("event_record_id values must be unique within an input dataset")
    ordered = sorted(normalised, key=lambda item: parse_timestamp(item["timestamp_utc"]))
    groups: list[list[dict[str, Any]]] = []
    for event in ordered:
        keys = _identity_keys(event)
        if not keys:
            continue
        timestamp = parse_timestamp(event["timestamp_utc"])
        matches: list[list[dict[str, Any]]] = []
        for group in groups:
            group_keys = set().union(*(_identity_keys(item) for item in group))
            first = parse_timestamp(group[0]["timestamp_utc"])
            last = parse_timestamp(group[-1]["timestamp_utc"])
            if keys & group_keys and timestamp - first <= timedelta(seconds=window_seconds) and timestamp >= last:
                matches.append(group)
        if not matches:
            groups.append([event])
        else:
            primary = matches[0]
            primary.append(event)
            for duplicate in matches[1:]:
                primary.extend(duplicate)
                groups.remove(duplicate)
            primary.sort(key=lambda item: parse_timestamp(item["timestamp_utc"]))

    correlations: list[dict[str, Any]] = []
    for index, group in enumerate(groups, start=1):
        if len(group) < min_shared_events:
            continue
        shared: set[tuple[str, str]] | None = None
        for event in group:
            keys = _identity_keys(event)
            shared = keys if shared is None else shared & keys
        matching = sorted(shared or set())
        correlations.append({
            "correlation_id": f"corr-{index:06d}",
            "correlation_type": "shared_identity" if matching else "identity_linked_sequence",
            "event_record_ids": [item["event_record_id"] for item in group],
            "matching_fields": [kind for kind, _ in matching],
            "matching_values": [value for _, value in matching],
            "time_window_seconds": window_seconds,
            "supporting_evidence": [item["event_record_id"] for item in group],
            "alternative_explanations": ["Repeated legitimate activity by the same identity may produce this association."],
            "limitations": ["Temporal and identity association does not establish causation or malicious intent."],
        })
    return correlations
