# IdentityStrike — Event Data Schema

**Document status:** Proposed technical specification
**Version:** 0.2
**Project:** IdentityStrike
**Researcher:** 404authority
**Purpose:** Define a consistent, traceable structure for representing security events, identity information, correlations and investigative findings.

---

## 1. Purpose and Design Principles

IdentityStrike needs a consistent way to represent evidence collected from different sources, including Windows Security logs, Sysmon, Active Directory and security monitoring tools.

The schema is intended to support three investigation conditions:

- **Condition A:** Individual security events are examined independently.
- **Condition B:** Related events are correlated using documented evidence.
- **Condition C:** Correlated events are enriched with Active Directory identity context.

The schema follows these principles:

1. **Preserve original evidence:** Normalisation must not replace or modify the original collected event.
2. **Maintain traceability:** Every derived result must be traceable to its supporting source records.
3. **Separate observation from interpretation:** Recorded activity, calculated relationships and investigative conclusions must remain distinguishable.
4. **Represent uncertainty:** Missing or unavailable information must not be silently treated as evidence that an activity did not occur.
5. **Avoid unsupported causal claims:** A relationship between two events does not automatically prove that one caused the other.
6. **Use stable identifiers:** Where available, use identifiers such as Active Directory object GUIDs and Windows Security Identifiers (SIDs) rather than relying only on account names.
7. **Preserve temporal context:** Directory relationships and event records must retain their respective observation and collection times.
8. **Support experimental fairness:** Each investigation condition must receive only the information permitted by its experimental design.

## 2. Data Domains

IdentityStrike will organise its data into five principal domains.

| Domain | Description | Potential sources |
|---|---|---|
| Security events | Authentication, account, process and system activity | Windows Security logs, Sysmon |
| Identity records | Accounts, groups, memberships and directory attributes | Active Directory, LDAP |
| Relationships | Recorded or derived connections between identities and resources | Active Directory, directory analysis |
| Investigation records | Correlations, enrichment and investigative findings | IdentityStrike processing outputs |
| Experimental records | Scenarios, ground truth, runs and evaluation results | Experimental documentation and laboratory records |

These domains must remain logically separate, even when they are linked during an investigation.

## 3. Normalised Security-Event Record

Every collected event should be represented using a common structure.

The following is the proposed initial record:

```json
{
  "event_record_id": "evt-000001",
  "event_source": "windows_security",
  "event_id": 4624,
  "event_version": null,
  "timestamp_utc": "2026-11-15T10:30:00Z",
  "timestamp_original": "2026-11-15T11:30:00+01:00",
  "computer_name": "WORKSTATION-01",
  "computer_id": null,
  "subject": {
    "account_name": "user01",
    "account_sid": null,
    "domain": "LAB"
  },
  "target": {
    "account_name": "user01",
    "account_sid": null,
    "domain": "LAB"
  },
  "related_identities": [],
  "activity": {
    "category": "authentication",
    "action": "logon_success"
  },
  "source_record": {
    "channel": "Security",
    "record_id": "12345",
    "raw_evidence_id": "evidence-000001",
    "sha256": null
  },
  "normalisation": {
    "schema_version": "0.2",
    "parser_version": null,
    "collection_time_utc": null
  }
}
```

**Important:** This is an illustrative structure, not a claim that every Windows event contains all these fields. The actual fields available depend on the event ID, event version, audit configuration and collection method.

Fields that cannot be established should be represented as `null` or recorded as unavailable. They must not be invented.

The subject and target fields must follow the semantics of the original event. Not every Windows event contains both. Additional named identities belong in `related_identities`; do not force a group member or other secondary principal into the actor or target fields. The current Windows collector maps common `Subject*`, `Target*`, and `Member*` fields conservatively and retains the original named EventData. See [Windows event collection](../docs/windows-event-collection.md).

### 3.1 Field Descriptions

| Field | Purpose |
|---|---|
| `event_record_id` | Unique identifier assigned to the normalised record |
| `event_source` | Origin of the event |
| `event_id` | Original event identifier, where applicable |
| `event_version` | Original event version, where available |
| `timestamp_utc` | Normalised event time in UTC |
| `timestamp_original` | Original timestamp and offset, where available |
| `computer_name` | Hostname recorded by the source |
| `computer_id` | Stable host identifier, if available |
| `subject` | Identity performing or initiating an activity, when defined by the event |
| `target` | Identity or resource acted upon, when defined by the event |
| `related_identities` | Additional identities explicitly named by the source event, such as a group member being added or removed |
| `activity` | Normalised description of the recorded activity |
| `source_record` | Information linking the record to its original evidence |
| `normalisation` | Information about the processing that produced the record |

Additional event-specific fields may be retained where required for accurate interpretation. Normalisation must not discard relevant original event information.

## 4. Identity Record

Active Directory identity information will be represented separately from security events.

Proposed structure:

```json
{
  "identity_id": "identity-000001",
  "object_guid": "EXAMPLE-OBJECT-GUID",
  "object_sid": "EXAMPLE-SID",
  "account_name": "user01",
  "object_type": "user",
  "domain": "lab.example",
  "enabled": true,
  "source": "active_directory",
  "directory_snapshot_id": "directory-snapshot-001",
  "observed_at_utc": "2026-11-15T10:00:00Z"
}
```

The following identity types may be represented:

- User accounts.
- Computer accounts.
- Security groups.
- Service accounts, where identifiable.
- Other relevant directory objects.

### 4.1 Identity Matching

IdentityStrike should prioritise identifiers according to their suitability for the available data.

For mapping an event identity to an Active Directory object:

1. Use an event SID and match it against the directory object's `objectSid`, where available.
2. Use an already established directory object GUID when a trusted mapping exists.
3. Use a domain-qualified account name when stronger identifiers are unavailable.
4. Use an account name alone only when no stronger identifier is available and ambiguity can be documented.

The `objectGUID` identifies a directory object, while the SID represents its Windows security identity. They must not be treated as the same identifier.

Account names can change or be reused. Matching by account name alone may therefore produce incorrect associations.

An identity match must retain information about the identifier used, the matching method and any ambiguity.

## 5. Identity Relationship Record

Relationships between directory objects will be represented separately.

Example:

```json
{
  "relationship_id": "rel-000001",
  "source_identity_id": "identity-000001",
  "relationship_type": "member_of",
  "target_identity_id": "identity-000002",
  "source": "active_directory",
  "directory_snapshot_id": "directory-snapshot-001",
  "observed_at_utc": "2026-11-15T10:00:00Z",
  "evidence_reference": "directory-snapshot-001"
}
```

Possible relationship types include:

- `member_of`
- `has_permission`
- `administers`
- `controls`
- `delegated_to`

These are proposed normalised labels, not a complete representation of all Active Directory permissions or directory relationships.

Every relationship must retain its source and observation time.

A relationship observed in a directory snapshot must not automatically be treated as proof that the same relationship existed at an earlier event time.

The system must also distinguish directly collected directory relationships from relationships calculated through graph analysis.

## 6. Event Correlation Record

Correlations will connect multiple event records when there is a documented reason to investigate them together.

Proposed structure:

```json
{
  "correlation_id": "corr-000001",
  "scenario_id": "EXP-001",
  "run_id": "run-000001",
  "event_record_ids": [
    "evt-000001",
    "evt-000002"
  ],
  "correlation_type": "shared_identity",
  "matching_fields": [
    "account_sid"
  ],
  "time_window_seconds": 300,
  "correlation_rule_id": "rule-001",
  "supporting_evidence": [
    "evt-000001",
    "evt-000002"
  ],
  "alternative_explanations": [],
  "limitations": [],
  "created_at_utc": "2026-11-15T10:35:00Z"
}
```

A correlation record must explain:

- Which records were linked.
- Which fields or identifiers were used.
- Whether a time window was applied.
- Which correlation rule was used.
- Why the records were considered related.
- What alternative explanations or limitations remain.

A correlation is an investigative association, not proof of causation or malicious activity.

## 7. Identity-Context Enrichment Record

Condition C will add relevant Active Directory context to an existing correlation or investigation.

Proposed structure:

```json
{
  "enrichment_id": "enrich-000001",
  "scenario_id": "EXP-001",
  "run_id": "run-000001",
  "correlation_id": "corr-000001",
  "identity_references": [
    "identity-000001"
  ],
  "relationship_references": [
    "rel-000001"
  ],
  "derived_context": {
    "privileged_group_membership": false,
    "relevant_relationships_found": [],
    "potential_path_identified": false
  },
  "directory_snapshot_reference": "directory-snapshot-001",
  "enrichment_time_utc": "2026-11-15T10:40:00Z",
  "limitations": []
}
```

Enrichment must distinguish between:

- Directly observed directory attributes.
- Recorded directory relationships.
- Relationships calculated by IdentityStrike.
- Information that could not be established.

A calculated path must not be described as proof that an account was compromised or that an attacker used that path.

The enrichment record must identify the directory snapshot used so that the origin and temporal limitations of the additional context remain clear.

## 8. Investigation Finding Record

Investigation findings will provide a structured record of what the available evidence supports.

Proposed structure:

```json
{
  "finding_id": "finding-000001",
  "scenario_id": "EXP-001",
  "run_id": "run-000001",
  "condition": "B",
  "finding_category": "authentication_activity",
  "supporting_event_ids": [
    "evt-000001"
  ],
  "supporting_correlation_ids": [],
  "supporting_enrichment_ids": [],
  "observation": "A successful authentication event was recorded.",
  "interpretation": "The available event evidence records a successful logon.",
  "confidence": "high",
  "confidence_basis": "The original event record is available and its relevant fields were successfully parsed.",
  "limitations": [],
  "created_at_utc": "2026-11-15T10:45:00Z"
}
```

Confidence labels are preliminary and must eventually be defined using explicit criteria.

They must describe confidence in the stated finding, not an unvalidated probability that an attack occurred.

For example, confidence that a successful logon event was correctly parsed is different from confidence that the logon was malicious.

## 9. Evidence Provenance and Integrity

Original evidence must be preserved separately from normalised and derived records.

The evidence structure should distinguish:

| Evidence category | Example |
|---|---|
| Raw evidence | Original EVTX file or exported event |
| Normalised evidence | Parsed event record |
| Derived evidence | Correlation or calculated identity path |
| Investigative output | Finding, explanation and limitations |

For each raw evidence file, record where possible:

- Evidence identifier.
- Original filename.
- Collection source.
- Collection time in UTC.
- Collection method.
- SHA-256 hash.
- Relevant host or system.
- Collection limitations.

A hash can help identify whether a file has changed after collection. It does not independently establish that the original evidence was authentic or complete.

Every derived finding should retain references to the records and analytical rules that produced it.

## 10. Missing Telemetry and Data Quality

IdentityStrike must explicitly record missing or unavailable information.

Examples include:

- A required Windows audit policy was not enabled.
- A relevant event was not generated.
- A log channel was unavailable.
- An event was collected but could not be parsed.
- An account could not be matched to a directory object.
- A directory snapshot was collected after the activity being investigated.
- A host was outside the collection scope.

Missing telemetry must not be interpreted as proof that the corresponding activity did not occur.

Data-quality issues should be recorded alongside the affected scenario, source or evidence record.

## 11. Time Handling

All normalised event timestamps should use UTC in ISO 8601 format.

Where available, preserve the original timestamp and its timezone offset.

The project must account for:

- Differences between host clocks.
- Clock drift.
- Timezone conversion.
- Event collection delays.
- Missing or unreliable timestamps.

A time-based correlation must document its chosen window and the limitations of using timestamps to associate events.

## 12. Relationship Between Data and Experimental Conditions

The three experimental conditions should use equivalent underlying security-event evidence.

| Information available | Condition A | Condition B | Condition C |
|---|---|---|---|
| Individual security events | Yes | Yes | Yes |
| Cross-event correlation | No | Yes | Yes |
| AD identity relationships | No | No | Yes |
| Calculated identity paths | No | No | Yes |

The conditions must remain separate during the investigation and evaluation process.

Ground-truth information may be retained independently for evaluating all three conditions, but it must not be exposed as investigative input to a condition unless explicitly permitted by the experimental design.

This separation is essential. If one condition receives additional security-event evidence rather than only additional identity context, the comparison may become unfair.

The experiment must record which evidence was available to each condition.

## 13. Implementation Boundaries

The initial schema is a design specification, not a completed implementation.

Before implementation:

1. Inspect actual Windows event records from the planned laboratory.
2. Confirm which fields are present for each selected event ID.
3. Document the mapping between original event fields and normalised fields.
4. Test how missing and inconsistent fields are handled.
5. Verify that each normalised record can be traced back to its original evidence.
6. Review whether the schema supports all three experimental conditions without giving one condition an unfair advantage.
7. Validate identity matching against actual Active Directory object identifiers.
8. Test the preservation of event and directory collection timestamps.

The schema may be revised when actual telemetry reveals limitations in the proposed structure.

---

**Current status:** Proposed schema only. No collection, correlation, enrichment or experimental performance results are claimed by this document.
