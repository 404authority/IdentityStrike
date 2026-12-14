"""Create privacy-conscious provenance manifests for experiment runs."""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import hashlib
import json
import uuid

from . import __version__


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def create_run_manifest(
    *,
    condition: str,
    artifacts: list[str],
    parameters: list[str] | None = None,
    notes: str = "",
) -> dict[str, Any]:
    """Hash explicitly supplied artifacts; record basenames, never absolute paths."""
    if condition not in {"A", "B", "C"}:
        raise ValueError("condition must be A, B, or C")
    if not artifacts:
        raise ValueError("at least one --artifact role=path is required")

    recorded: list[dict[str, Any]] = []
    roles: set[str] = set()
    for entry in artifacts:
        if "=" not in entry:
            raise ValueError(f"invalid artifact {entry!r}; expected role=path")
        role, raw_path = entry.split("=", 1)
        role = role.strip()
        if not role or not raw_path.strip():
            raise ValueError(f"invalid artifact {entry!r}; role and path are required")
        if role in roles:
            raise ValueError(f"duplicate artifact role: {role}")
        roles.add(role)
        path = Path(raw_path).expanduser()
        if not path.is_file():
            raise ValueError(f"artifact does not exist or is not a file: {path.name}")
        recorded.append({
            "role": role,
            "filename": path.name,
            "size_bytes": path.stat().st_size,
            "sha256": _sha256(path),
        })

    parsed_parameters: dict[str, str] = {}
    for entry in parameters or []:
        if "=" not in entry:
            raise ValueError(f"invalid parameter {entry!r}; expected key=value")
        key, value = entry.split("=", 1)
        key = key.strip()
        if not key or key in parsed_parameters:
            raise ValueError(f"empty or duplicate parameter key: {key!r}")
        parsed_parameters[key] = value

    return {
        "manifest_version": "1.0",
        "run_id": str(uuid.uuid4()),
        "created_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "identitystrike_version": __version__,
        "condition": condition,
        "parameters": parsed_parameters,
        "artifacts": recorded,
        "notes": notes,
        "privacy": {
            "absolute_paths_recorded": False,
            "artifact_contents_embedded": False,
            "warning": "Filenames and hashes can still be sensitive metadata; review before publication."
        },
        "limitations": [
            "A hash supports integrity checking; it does not prove when, where, or how an artifact was collected.",
            "A manifest does not establish ground truth or validate the experimental condition.",
            "Record only authorised, appropriately protected research artifacts."
        ],
    }


def write_run_manifest(path: str | Path, manifest: dict[str, Any]) -> None:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="\n") as handle:
        json.dump(manifest, handle, indent=2, sort_keys=True)
        handle.write("\n")
