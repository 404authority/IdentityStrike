# IdentityStrike — Experiment Register

**Document status:** Initial experimental management specification
**Version:** 0.2
**Purpose:** Track the planning, execution, evidence collection, and analysis of all controlled IdentityStrike experiments.

This register tracks every controlled experiment conducted during the research project.

No experiment should be marked completed without supporting evidence. No result should be classified as valid without an appropriate review of its methodology and data quality.

## 1. Experiment Status Definitions

- **PLANNED:** Designed but not executed.
- **READY:** Laboratory, prerequisites, and evidence-collection requirements have been verified.
- **RUNNING:** Experiment execution is in progress.
- **COMPLETED:** Execution has finished and the collected evidence has been preserved.
- **FAILED:** The intended test activity could not be completed.
- **INVALID:** Results cannot be used for the intended evaluation because of a methodological or data-quality problem.
- **ANALYSED:** Results have been reviewed and evaluated against the research methodology.

A failed experiment is not automatically invalid. For example, a test action may fail while still producing useful evidence about the system's behaviour.

Status changes must be supported by documented information.

## 2. Experiment Register

| Experiment ID | Description | Primary activity | Status | Evidence location |
|---|---|---|---|---|
| EXP-001 | Normal authentication baseline | Ordinary successful authentication | PLANNED | Pending |
| EXP-002 | Controlled failed authentication activity | Unsuccessful authentication attempts | PLANNED | Pending |
| EXP-003 | Controlled privilege and group-membership change | Account or group modification | PLANNED | Pending |
| EXP-004 | Controlled multi-stage identity activity | Multiple related identity and authentication activities | PLANNED | Pending |
| EXP-005 | Benign administrative activity | Legitimate account and directory administration | PLANNED | Pending |

**Important:** All five experiments are activity scenarios. They are not separate investigation conditions.

Each experiment should be evaluated under the three investigation conditions wherever the available evidence permits.

## 3. Relationship to Investigation Conditions

IdentityStrike uses three investigation conditions:

### Condition A — Event-based

Individual security events are examined without cross-event correlation or identity graph context.

### Condition B — Correlation-based

Security events are correlated using documented attributes such as:

- Timestamps.
- Account identifiers.
- Hostnames.
- Logon identifiers.
- Available event identifiers.
- Other validated matching attributes.

### Condition C — Identity-enriched

The correlated evidence from Condition B is supplemented with relevant Active Directory identity relationships and membership-chain context. The current prototype does not calculate effective permissions or full attack paths.

### Comparison requirements

For a fair comparison:

1. Preserve the underlying evidence collected during each experiment.
2. Evaluate the same experimental activity under A, B, and C wherever possible.
3. Record which evidence and information sources are available to each condition.
4. Keep independently documented ground truth separate from investigation outputs.
5. Record unavailable or inapplicable conditions rather than inventing results.
6. Do not assume Condition C will outperform the other conditions.

The purpose is to measure whether identity context provides additional investigative value, not to demonstrate a predetermined result.

## 4. Individual Experiment Record

Create an individual execution record for every experiment run.

### 4.1 Experiment identification

**Experiment ID:**

**Run ID:**

**Experiment title:**

**Date and time:**

**Researcher:**

**Procedure reference:**

### 4.2 Objective and design

**Objective:**

**Research question or hypothesis addressed:**

**Experimental activity:**

**Expected outcome:**

**Initial conditions:**

**Test identities:**

**Target systems:**

**Laboratory configuration:**

**Relevant audit policies:**

**Time synchronisation status:**

### 4.3 Execution record

**Execution start time:**

**Execution end time:**

**Procedure performed:**

**Actual outcome:**

**Unexpected behaviour:**

**Execution errors:**

**Deviations from the approved procedure:**

### 4.4 Evidence collection

**Expected telemetry:**

**Observed telemetry:**

**Source systems:**

**Relevant Event IDs:**

**Evidence references:**

**Evidence hashes, where applicable:**

**Collection timestamps:**

**Missing telemetry or collection errors:**

**Known data-quality limitations:**

### 4.5 Ground truth

**Independently documented test activity:**

**Expected state before execution:**

**Expected state after execution:**

**Observed state changes:**

**Ground-truth evidence references:**

Ground truth must be documented independently of IdentityStrike's correlation and enrichment outputs.

### 4.6 Result classification

**Experiment execution status:**

**Evidence quality assessment:**

**Result validity:**

**Reason for classification:**

An experiment may be completed but unsuitable for a particular evaluation if required telemetry is missing or the evidence cannot establish the intended activity.

## 5. Investigation Evaluation Record

Create a separate evaluation record for each experiment run.

### 5.1 Condition A — Event-based

**Evidence supplied:**

**Findings:**

**Identified activities:**

**Identified accounts and systems:**

**Missed activities:**

**False or unsupported findings:**

**Investigation time:**

**Limitations:**

### 5.2 Condition B — Correlation-based

**Evidence supplied:**

**Correlation rules used:**

**Matching attributes:**

**Correlation time windows:**

**Findings:**

**Identified activities:**

**Missed activities:**

**False or unsupported findings:**

**Investigation time:**

**Limitations:**

### 5.3 Condition C — Identity-enriched

**Evidence supplied:**

**Directory snapshot reference:**

**Identity relationships used:**

**Enrichment rules:**

**Calculated paths or relationships:**

**Findings:**

**Identified activities:**

**Missed activities:**

**False or unsupported findings:**

**Investigation time:**

**Limitations:**

### 5.4 Comparative evaluation

**Comparison of A, B, and C:**

**Identification accuracy:**

**Investigation completeness:**

**Evidence traceability:**

**Identity and relationship accuracy:**

**Investigation time comparison:**

**Additional processing requirements:**

**False associations or unsupported conclusions:**

**Overall interpretation:**

**Conclusion:**

The evaluation must distinguish directly observed evidence from derived information and unknown facts.

## 6. Evidence Organisation

Each experiment run should have a unique identifier.

A proposed evidence structure is:

```text
evidence/
    EXP-001/
        RUN-001/
            ground-truth/
            raw-events/
            normalised-events/
            correlation-outputs/
            identity-enrichment/
            investigation-results/
            manifests/
```

The same structure may be adapted for the remaining experiments.

Original evidence must be preserved separately from processed outputs.

Raw Windows event logs and other sensitive evidence should remain in controlled local storage unless they have been reviewed and sanitised for publication.

The public repository should contain only appropriate documentation, synthetic examples, and sanitised evidence.

## 7. Experiment Validity and Reproducibility

Before an experiment is classified as valid for analysis, review:

- Whether the intended activity was performed.
- Whether the starting laboratory state was documented.
- Whether the relevant systems and identities were identified.
- Whether expected telemetry was collected.
- Whether timestamps and system clocks were sufficiently consistent.
- Whether the original evidence was preserved.
- Whether the procedure and deviations were recorded.
- Whether ground truth was documented independently.
- Whether the same evidence was used fairly across the investigation conditions.

If a requirement is not met, document the limitation and determine whether the experiment can still support a narrower evaluation.

Do not silently discard unsuccessful, incomplete, or inconvenient results.

## 8. Experiment Register Maintenance

The experiment register must be updated whenever an experiment changes status.

Each execution must have its own Run ID. Repeated executions of the same experiment must not overwrite earlier records.

Where an experiment is repeated:

- Preserve each run separately.
- Record the reason for repetition.
- Document any changes to the procedure or environment.
- Identify which run is used for each analysis and why.

## 9. Current Research Status

All five experiments are currently **PLANNED**.

No experimental execution, evidence collection, or comparative evaluation is claimed to have been completed.

The register will be updated as the laboratory is implemented and the experimental procedures are validated.
