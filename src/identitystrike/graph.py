"""Explainable traversal of direct AD membership edges (not ACL attack-path analysis)."""
from __future__ import annotations
from collections import defaultdict, deque
from typing import Any


def find_membership_paths(
    identities: list[dict[str, Any]],
    relationships: list[dict[str, Any]],
    *,
    target_group_ids: list[str],
    max_depth: int = 8,
) -> list[dict[str, Any]]:
    """Find directed member_of paths from non-group identities to explicitly supplied groups.

    A path is only a membership chain. It does not imply effective permissions,
    exploitability, control, or a viable attack path.
    """
    if max_depth < 1:
        raise ValueError("max_depth must be >= 1")
    identity_by_id: dict[str, dict[str, Any]] = {}
    for item in identities:
        identity_id = item.get("identity_id")
        if not identity_id:
            continue
        if not isinstance(identity_id, str) or not identity_id.strip():
            raise ValueError("identity_id values must be strings")
        if identity_id in identity_by_id:
            raise ValueError(f"duplicate identity_id: {identity_id}")
        identity_by_id[str(identity_id)] = item
    if any(not isinstance(target, str) or not target.strip() for target in target_group_ids):
        raise ValueError("target_group_ids must contain non-empty strings")
    targets = set(target_group_ids)
    unknown = sorted(target for target in targets if target not in identity_by_id)
    if unknown:
        raise ValueError("unknown target group identity_id(s): " + ", ".join(unknown))
    for target in targets:
        if identity_by_id[target].get("object_type") != "group":
            raise ValueError(f"target {target} is not typed as a group")

    adjacency: dict[str, list[str]] = defaultdict(list)
    for relation in relationships:
        if not isinstance(relation, dict):
            raise ValueError("each relationship must be an object")
        if relation.get("relationship_type") != "member_of":
            continue
        source, target = relation.get("source_identity_id"), relation.get("target_identity_id")
        if source is None or target is None:
            continue
        if not isinstance(source, str) or not isinstance(target, str):
            raise ValueError("membership relationship endpoints must be strings")
        if source in identity_by_id and target in identity_by_id:
            adjacency[source].append(target)

    results: list[dict[str, Any]] = []
    for start, identity in sorted(identity_by_id.items()):
        if identity.get("object_type") == "group" or start in targets:
            continue
        queue = deque([(start, [start])])
        while queue:
            current, path = queue.popleft()
            if len(path) - 1 >= max_depth:
                continue
            for parent in sorted(set(adjacency.get(current, []))):
                if parent in path:
                    continue
                next_path = path + [parent]
                if parent in targets:
                    results.append({
                        "path_id": f"path-{len(results)+1:06d}",
                        "start_identity_id": start,
                        "target_group_id": parent,
                        "identity_path": next_path,
                        "path_length": len(next_path) - 1,
                        "relationship_basis": "direct_member_of_edges",
                        "limitations": [
                            "Membership reachability is not proof of effective permissions or exploitability.",
                            "Only relationships present in the supplied snapshot are considered.",
                            "ACLs, privileges, trusts, GPOs, sessions, delegation, and resource access are not modelled."
                        ]
                    })
                else:
                    queue.append((parent, next_path))
    return results
