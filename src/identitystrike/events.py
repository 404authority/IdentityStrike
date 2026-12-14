"""Validation and conservative normalisation of IdentityStrike event records."""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any


REQUIRED_EVENT_FIELDS = ("event_record_id", "event_source", "timestamp_utc", "computer_name", "event_id")


def parse_timestamp(value: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("timestamp_utc must be a non-empty ISO-8601 string")
    candidate = value.strip()
    if candidate.endswith("Z"):
        candidate = candidate[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(candidate)
    except ValueError as exc:
        raise ValueError(f"invalid ISO-8601 timestamp: {value}") from exc
    if parsed.tzinfo is None:
        raise ValueError("timestamp_utc must include a timezone offset")
    return parsed.astimezone(timezone.utc)


def validate_event(event: dict[str, Any]) -> list[str]:
    if not isinstance(event, dict):
        return ["event record must be an object"]
    errors = [f"missing required field: {field}" for field in REQUIRED_EVENT_FIELDS if field not in event]
    for field in ("event_record_id", "event_source", "computer_name"):
        if field in event and (not isinstance(event[field], str) or not event[field].strip()):
            errors.append(f"{field} must be a non-empty string")
    if "event_id" in event and (
        isinstance(event["event_id"], bool) or not isinstance(event["event_id"], (int, str))
        or (isinstance(event["event_id"], str) and not event["event_id"].strip())
    ):
        errors.append("event_id must be a non-empty integer or string")
    if "timestamp_utc" in event:
        try:
            parse_timestamp(event["timestamp_utc"])
        except ValueError as exc:
            errors.append(str(exc))
    for section in ("subject", "target", "activity", "source_record", "normalisation"):
        if section in event and event[section] is not None and not isinstance(event[section], dict):
            errors.append(f"{section} must be an object when supplied")
    if "related_identities" in event:
        related = event["related_identities"]
        if not isinstance(related, list) or any(not isinstance(item, dict) for item in related):
            errors.append("related_identities must be a list of objects when supplied")
    return errors


def normalise_event(event: dict[str, Any]) -> dict[str, Any]:
    """Return a copy with a canonical UTC timestamp; never mutate the input."""
    errors = validate_event(event)
    if errors:
        raise ValueError("; ".join(errors))
    result = dict(event)
    result["timestamp_original"] = result.get("timestamp_original", result["timestamp_utc"])
    result["timestamp_utc"] = parse_timestamp(result["timestamp_utc"]).isoformat().replace("+00:00", "Z")
    result.setdefault("normalisation", {})
    result["normalisation"] = {
        **(result["normalisation"] or {}),
        "schema_version": (result.get("normalisation") or {}).get("schema_version", "0.2"),
    }
    return result
