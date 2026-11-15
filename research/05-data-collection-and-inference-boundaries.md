# Data Collection and Inference Boundaries

**Project:** IdentityStrike
**Researcher:** 404authority
**Version:** 0.2
**Status:** Proposed technical and research specification

## 1. Purpose

This document defines the data IdentityStrike intends to collect, the conclusions it may derive from that data and the conclusions it must not make without sufficient evidence.

The objective is to establish a defensible boundary between observed system activity, derived analytical findings and unknown conditions.

IdentityStrike must not present assumptions as facts. Every analytical finding must be traceable to its supporting evidence and the method used to derive it.

The specification also establishes the data-handling requirements for comparing the three experimental investigation conditions:

- Condition A: Event-based investigation.
- Condition B: Correlation-based investigation.
- Condition C: Identity-enriched investigation.

## 2. Data Domains

### 2.1 Identity and Permission Data

**Potential sources:**

- Microsoft Active Directory Domain Services.
- LDAP directory queries.
- BloodHound Community Edition.
- SharpHound collection data.

**Data categories:**

- User and computer accounts.
- Service accounts.
- Security groups and group membership.
- Privileged group membership.
- Selected account properties.
- Access control relationships.
- Delegated permissions.
- Domain and organisational unit relationships.

**Permitted analysis:**

- Identification of recorded privileged identities.
- Identification of recorded permission relationships.
- Construction of identity relationship graphs.
- Calculation of graph paths to selected privileged identities.
- Identification of relevant relationships involving event-associated identities.
- Comparison of identity relationships across controlled directory snapshots.

**Limitations:**

- A graph path does not prove that an attack occurred.
- A recorded permission does not prove that it was exercised.
- Incomplete collection may result in missing relationships.
- Theoretical reachability does not establish practical exploitability.
- A directory snapshot represents the relationships collected at a particular time, not necessarily the relationships that existed when an earlier event occurred.

### 2.2 Authentication and System Activity

**Potential sources:**

- Windows Security Event Log.
- Sysmon Operational Event Log.
- PowerShell Operational Event Log.
- Selected Windows system and application logs.

**Candidate Windows Security events:**

| Event ID | Description |
|---|---|
| 4624 | Successful logon |
| 4625 | Failed logon |
| 4648 | Explicit credentials used |
| 4672 | Special privileges assigned to a new logon |
| 4720 | User account created |
| 4728 | Member added to a security-enabled global group |
| 4732 | Member added to a security-enabled local group |
| 4738 | User account changed |
| 4768 | Kerberos authentication ticket requested |
| 4769 | Kerberos service ticket requested |

**Candidate Sysmon events:**

| Event ID | Description |
|---|---|
| 1 | Process creation |
| 3 | Network connection |
| 10 | Process access |
| 11 | File creation |
| 12â€“14 | Registry activity |

These events are candidate sources. Their availability depends on operating system configuration, audit policies, Sysmon configuration and collection permissions.

The presence of an event must not automatically be interpreted as evidence of malicious behaviour. Its meaning must be considered in the context of the recorded activity and other available evidence.

### 2.3 Detection and Investigation Data

**Potential sources:**

- Wazuh alerts.
- Wazuh-collected Windows events.
- Original Windows event records.
- IdentityStrike correlation records.
- IdentityStrike enrichment records.

**Potential fields:**

- Alert identifier.
- Original event identifier.
- Timestamp.
- Host identifier.
- Subject and target account identifiers.
- Detection rule identifier.
- Rule description.
- Severity.
- Correlation references.
- Relevant identity graph relationships.
- Directory snapshot reference.

Original event evidence must be preserved alongside normalised records.

Detection alerts must remain distinguishable from the original events that generated them. An alert is an analytical output, not an independent confirmation that an attack occurred.

## 3. Evidence Classification

IdentityStrike will distinguish three evidence categories.

### 3.1 Observed

Information directly recorded by an authoritative data source.

Examples:

- Windows recorded a successful logon.
- Active Directory recorded a group membership relationship in a collected directory snapshot.
- Sysmon recorded process creation.
- A Windows Security event recorded an account modification.

Observed information must retain its source reference and collection context.

### 3.2 Derived

Information calculated from observed data through documented analytical rules.

Examples:

- A graph path exists between an ordinary account and a privileged account in a collected directory snapshot.
- Two events meet a defined correlation rule.
- An event-associated identity maps to a directory object using a documented identifier.
- A specific relationship is present in one directory snapshot but absent in another.

Derived findings must identify the analytical method and the underlying observed information.

### 3.3 Unknown

Information that cannot be established from the collected evidence.

Examples:

- Whether an account's legitimate owner performed an action.
- Whether an attacker possesses an account's credentials.
- Whether an unobserved action occurred.
- Whether a theoretical attack path is practically exploitable under all environmental conditions.
- Whether two correlated events were caused by the same actor when the available evidence cannot establish that relationship.

Unknown information must remain explicitly unknown rather than being converted into an assumed conclusion.

## 4. Permitted Inferences

IdentityStrike may:

1. Identify recorded identity relationships.
2. Calculate potential attack paths within a collected identity graph.
3. Identify accounts and computers appearing along those paths.
4. Correlate events using documented account, host, process and temporal relationships.
5. Identify whether an alert concerns an identity appearing on a calculated attack path.
6. Compare identity relationships across controlled directory snapshots.
7. Measure investigative performance against independently documented experimental ground truth.
8. Identify missing telemetry and limitations affecting an investigation.
9. Compare the additional information available under Conditions A, B and C.

Every derived finding must reference its supporting evidence, analytical method and relevant collection context.

## 5. Prohibited Claims

IdentityStrike must not automatically claim:

- An account is compromised because it has excessive permissions.
- A privilege escalation occurred because a graph path exists.
- A process is malicious because it was recorded.
- Two events belong to the same attack solely because they occurred close together.
- An alert proves that an attack occurred.
- The absence of an alert proves that no attack occurred.
- A remediation has secured the entire environment because one attack path disappeared.
- An identity relationship existed at the time of an event solely because it appears in a later directory snapshot.
- An account's involvement proves that its legitimate owner performed the associated activity.

These conclusions require additional evidence and, where appropriate, human investigation.

## 6. Correlation Requirements

Each correlation must document:

- The records being correlated.
- The identifiers used.
- The time interval applied.
- The relationship between the records.
- The correlation rule.
- The alternative explanations considered.
- Missing information that may affect the result.
- The resulting correlation reference.

Temporal proximity alone must not be treated as proof of causation.

Where evidence is insufficient, the system must report an inconclusive result rather than force a correlation.

Identity mapping must distinguish between a directly recorded account identifier and a directory object to which that identifier has been mapped.

Where possible, stable identifiers such as Active Directory object GUIDs should be used. Where only a username or other non-unique attribute is available, the mapping limitations must be recorded.

## 7. Data Quality Controls

IdentityStrike must record:

- Collection timestamps.
- Event timestamps and their time-zone basis.
- Source system identifiers.
- Collection coverage.
- Missing telemetry.
- Duplicate records.
- Data parsing failures.
- Directory snapshot identifiers.
- Relevant collection and audit configuration.
- Normalisation and mapping rules.
- Source data references.

Where practical, stable identifiers such as Active Directory object GUIDs must be preferred over account display names.

Directory information and event information must retain their respective collection times so that historical relationships are not incorrectly assumed to represent the state of the directory at the time of an event.

Original records must be preserved before normalisation or analytical processing.

## 8. Proposed Data Schema

The following fields form an initial conceptual schema. The implementation may separate them into event, identity, relationship, correlation and investigation records.

| Field | Description | Classification |
|---|---|---|
| event_id | Original event identifier | Observed |
| timestamp | Recorded event time | Observed |
| source_host | Event-generating host | Observed |
| subject_account | Account identifier recorded in the event | Observed |
| target_account | Target account, if recorded | Observed |
| process_guid | Sysmon process identifier, if available | Observed |
| event_type | Normalised event category | Derived |
| identity_relationship | Directory relationship in a collected snapshot | Observed |
| directory_snapshot_id | Identifier of the directory collection snapshot | Observed |
| mapped_identity_id | Directory object mapped to an event identity | Derived |
| graph_path_id | Calculated graph path identifier | Derived |
| correlation_reason | Reason for event association | Derived |
| correlation_rule_id | Rule used to associate records | Derived |
| confidence | Defined strength of a particular analytical relationship | Derived |
| evidence_status | Observed, derived or unknown | Classification |

The confidence field must not be interpreted as the probability that an attack occurred unless a separate, validated statistical model supports that interpretation.

The schema is preliminary and will be refined during implementation.

## 9. Experimental Ground Truth and Evaluation Boundaries

Experimental ground truth must be documented independently of IdentityStrike's detection, correlation and enrichment outputs.

For each controlled scenario, the research record should establish:

- The intended laboratory activity.
- The identities and systems involved.
- The expected observable events.
- The relevant directory relationships.
- The expected activity sequence, where applicable.
- The telemetry available for collection.
- Any known limitations or missing observations.

The same underlying experimental activity and evidence should be evaluated under Conditions A, B and C wherever possible.

The study must distinguish between:

- Activities that were deliberately performed in the laboratory.
- Activities that were successfully recorded by available telemetry.
- Relationships that were independently documented in Active Directory.
- Conclusions calculated by IdentityStrike.

This distinction is necessary to avoid using IdentityStrike's own outputs as the sole basis for declaring those outputs correct.

## 10. Research and Safety Boundaries

All experimental data must originate from an isolated, authorised laboratory environment.

The project will use synthetic identities and controlled test activity.

Sensitive credentials, passwords, authentication tokens and unnecessary personal information must not be included in the published repository.

Evidence must be sanitised before publication.

Raw event exports and sensitive laboratory data must be stored separately from the public source repository unless they have been specifically reviewed and approved for release.

The project must distinguish between a controlled simulation and a real-world security incident.

## 11. Design Principle

IdentityStrike is an evidence-driven security investigation framework.

Its outputs must distinguish:

- What was collected.
- What was calculated.
- What remains unknown.

Every derived finding should be explainable, reproducible where practical and traceable to its supporting evidence.

The system must prefer an explicit uncertainty statement over an unsupported security conclusion.

---

**Status:** Proposed specification. To be validated and refined during laboratory design and implementation.
