# IdentityStrike â€” Experimental Scenario Design

**Document status:** Proposed experimental design
**Version:** 0.2
**Purpose:** Define controlled activities for evaluating the investigative value of Active Directory identity context.

## 1. Experimental Objective

The experiments will examine whether Active Directory identity context improves the interpretation and investigation of security-event evidence when compared with:

- **Condition A:** Individual event analysis.
- **Condition B:** Correlated event analysis.
- **Condition C:** Correlated event analysis enriched with Active Directory identity context.

The scenarios will test both security-relevant and legitimate activities.

The objective is not to demonstrate that Condition C is superior in advance. The objective is to measure whether it provides a demonstrable improvement, no meaningful difference, or introduces additional investigative errors.

The five scenarios represent controlled activity types. Each applicable scenario will be evaluated under all three investigation conditions.

## 2. Experimental Principles

All scenarios must follow these principles:

1. **Controlled execution:** Activities must occur in an isolated laboratory environment under the researcher's control.
2. **Repeatability:** Each scenario must have documented execution steps and expected observations.
3. **Independent ground truth:** Expected and actual activities must be documented independently of IdentityStrike's outputs.
4. **Equivalent evidence:** Conditions A, B, and C must receive equivalent underlying security-event evidence wherever possible.
5. **Benign comparison:** Legitimate activities must be included to examine false positives and misleading interpretations.
6. **Evidence preservation:** Original event records must be retained separately from processed outputs.
7. **No assumed outcomes:** Expected events are hypotheses until confirmed by actual collection.
8. **Scope limitation:** No testing against external systems, accounts, or networks.
9. **Consistent evaluation:** The same scoring criteria and investigation instructions must be used across conditions.
10. **Transparent reporting:** Failed executions, missing telemetry, and unexpected findings must be documented.

## 3. Proposed Scenarios

### EXP-001 â€” Normal Authentication Baseline

**Category:** Benign activity

**Objective:** Establish how ordinary authentication activity appears in the laboratory.

**Controlled activity:**

- Authenticate using a standard laboratory user account.
- Access an authorised laboratory workstation.
- Record the relevant authentication activity.
- Capture the relevant account and system context.

**Candidate telemetry:**

- Event ID 4624.
- Event ID 4768, where applicable.
- Event ID 4769, where applicable.

**Expected investigative challenge:**

A successful authentication event should not automatically be classified as suspicious.

**Research value:**

Establishes a baseline for ordinary authentication and provides benign evidence for comparison across the three investigation conditions.

### EXP-002 â€” Controlled Failed Authentication Activity

**Category:** Security-relevant activity

**Objective:** Examine how unsuccessful authentication attempts are represented and interpreted.

**Controlled activity:**

- Use a designated laboratory account.
- Perform a small, predefined number of unsuccessful authentication attempts.
- Use a documented test procedure rather than an uncontrolled password-guessing exercise.
- Record the account, source system, execution time, and intended activity.

**Candidate telemetry:**

- Event ID 4625.
- Related authentication records, where generated.

**Expected investigative challenge:**

Determine whether the available evidence supports identification of repeated failed authentication activity without assuming that an account was compromised.

**Research value:**

Tests the value of event-level evidence and correlation when examining repeated authentication failures.

### EXP-003 â€” Controlled Security-Group Membership Change

**Category:** Security-relevant activity

**Objective:** Examine how a recorded directory group membership change can be interpreted using event evidence and identity context.

**Controlled activity:**

- Use designated laboratory user and security-group objects.
- Perform a documented membership change.
- Record the affected account, group, administrator account, and execution time.
- Capture the relevant directory state before and after the activity.
- Document the security purpose and permissions associated with the selected group.

**Candidate telemetry:**

- Event ID 4728, where a security-enabled global group is modified.
- Event ID 4732, where a security-enabled local group is modified.
- Relevant Active Directory membership information.

**Expected investigative challenge:**

Determine whether the change can be associated with the correct identity and whether the group relationship provides useful additional investigative context.

**Research value:**

Tests the contribution of directory relationships to the interpretation of a security-relevant administrative action.

The experiment must distinguish the recorded membership change from any inferred privilege impact. The significance of the change depends on the actual permissions and role of the affected group.

### EXP-004 â€” Controlled Multi-Stage Identity Activity

**Category:** Security-relevant activity

**Objective:** Examine whether multiple recorded identity-related activities can be investigated more effectively when their relationships are considered.

**Proposed controlled sequence:**

1. Create or prepare a designated laboratory user account.
2. Record its initial directory attributes and group memberships.
3. Perform a documented authentication activity.
4. Change the account's membership in a designated laboratory security group.
5. Perform a subsequent authorised authentication using the test account.
6. Collect relevant security events and directory snapshots.
7. Document the actual sequence and any unexpected behaviour.

The precise group and permissions will be selected during laboratory design.

The experiment must use a controlled, non-production identity environment. It must not assume that the group change results in special privileges unless the group's permissions and subsequent logon evidence establish that relationship.

**Candidate telemetry:**

- Event ID 4720, if account creation is part of the execution.
- Event ID 4728 or 4732, depending on the group changed.
- Event ID 4624.
- Event ID 4672, if the resulting logon receives special privileges.
- Relevant Kerberos events, where generated.

**Expected investigative challenge:**

Determine whether the evidence supports a coherent sequence of identity-related activity and whether directory relationships provide useful additional context.

Investigators must distinguish temporal proximity and recorded relationships from proven causation.

**Research value:**

This is the primary candidate for evaluating the difference between event-level analysis, event correlation, and identity-context enrichment.

### EXP-005 â€” Benign Administrative Group Change

**Category:** Benign activity

**Objective:** Determine whether legitimate administrative activity can be interpreted correctly when similar event types are present.

**Controlled activity:**

- Use a designated administrator account.
- Add a designated test user to an ordinary, non-privileged laboratory security group.
- Record the legitimate administrative reason for the change.
- Capture the directory state before and after the activity.
- Collect the relevant event evidence.

**Candidate telemetry:**

- Event ID 4728 or 4732, depending on the group type.
- Relevant Active Directory membership information.

**Expected investigative challenge:**

A group membership change is not inherently malicious. The investigation must consider the group, the affected identity, the recorded action, and the available context.

**Research value:**

Provides a benign comparison for evaluating whether identity context improves interpretation without creating unsupported suspicion.

## 4. Scenario Comparison Matrix

| Scenario | Activity type | Main evidence | Primary research purpose |
|---|---|---|---|
| EXP-001 | Benign | Successful authentication | Establish baseline |
| EXP-002 | Security-relevant | Failed authentication | Examine event correlation |
| EXP-003 | Security-relevant | Security-group membership change | Examine directory context |
| EXP-004 | Security-relevant | Multi-stage identity activity | Primary A/B/C comparison |
| EXP-005 | Benign | Ordinary group membership change | Examine false-positive risk |

These are proposed scenarios. Their final design will depend on the capabilities and telemetry of the laboratory environment.

## 5. Applying the Three Investigation Conditions

Each applicable scenario will be assessed under the following conditions.

### Condition A â€” Individual Event Analysis

The investigator receives the relevant individual security-event records.

No cross-event correlation or Active Directory relationship enrichment is provided.

### Condition B â€” Correlated Event Analysis

The investigator receives the same underlying event evidence, with documented correlations based on available identifiers, timestamps, hosts, and account relationships.

No additional Active Directory attack-path context is provided.

### Condition C â€” Correlated Event Analysis with Identity Context

The investigator receives the same event evidence and correlation information as Condition B, together with relevant Active Directory identity records and relationships.

The additional context must be traceable to the directory snapshot used.

### Comparison controls

To support a fair comparison:

- Use the same underlying experimental activity and event evidence across conditions wherever possible.
- Apply consistent investigation instructions and evaluation criteria.
- Document the order in which conditions are examined.
- Where practical, use counterbalanced investigation order or separate investigation sessions to reduce learning effects.
- Do not reveal ground-truth findings to investigators before they complete their assessments.
- Record unavailable evidence or inapplicable conditions explicitly.
- Keep the evaluation criteria independent of the output generated by any one condition.

If only one investigator is available, the limitation must be documented. The study must not claim that investigator bias has been eliminated.

## 6. Ground-Truth Recording

Before each experiment, create an independent record containing:

- Scenario identifier.
- Execution date and time.
- Test accounts and systems.
- Intended activity.
- Exact execution steps.
- Expected security events.
- Expected directory changes.
- Initial directory state.
- Actual activity completed.
- Final directory state.
- Collection limitations.
- Deviations from the planned procedure.

Expected observations must remain separate from actual observations.

Ground truth must be established using independently recorded execution actions, system state, and available original evidence.

A scenario must not be marked successful merely because IdentityStrike produced an expected alert or finding.

## 7. Evaluation Considerations

The experiments should eventually measure:

- Correct identification of the activity.
- Correct association of events with identities and systems.
- Correct interpretation of relevant group relationships.
- Completeness of investigative context.
- Incorrect or unsupported conclusions.
- False-positive findings on benign scenarios.
- Missed relevant activities.
- Investigation time, where it can be measured consistently.
- Evidence traceability and reproducibility.

Precision, recall, and F1-score may be used where the evaluation unit and ground-truth labels are clearly defined.

Investigation time and context completeness should be evaluated separately from detection accuracy.

The evaluation should also consider whether additional identity context introduces misleading relationships or unnecessary investigative complexity.

## 8. Repeatability and Experimental Controls

Where practical:

- Repeat each scenario under the same laboratory configuration.
- Record changes in audit settings and system configuration.
- Use consistent time synchronisation.
- Preserve separate evidence sets for each execution.
- Use the same underlying event evidence across Conditions A, B, and C.
- Record every failed or incomplete execution.
- Avoid changing a scenario after observing its results without documenting the change.
- Record the software versions and configuration relevant to evidence collection and processing.
- Restore the documented initial laboratory state where required between runs.

The number of repetitions will be determined after the laboratory environment and practical collection capabilities have been established.

## 9. Safety Boundaries

All activities must be performed in a dedicated virtual laboratory.

The research will not:

- Target real organisations or third-party systems.
- Use real user credentials.
- Modify production directory environments.
- Perform uncontrolled password attacks.
- Introduce malware or destructive payloads.
- Claim real-world compromise based solely on simulated activity.
- Transfer sensitive client information into the laboratory.

## 10. Current Status

**Status:** Proposed scenarios.

Execution steps, event availability, ground truth, investigation procedures, and evaluation criteria remain subject to laboratory validation.

No scenario execution or experimental result is claimed to have been completed.
