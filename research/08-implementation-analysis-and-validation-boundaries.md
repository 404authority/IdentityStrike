# Implementation analysis and validation boundaries

**Project:** IdentityStrike  
**Implementation version:** 0.3.0  
**Analysis type:** Software and research-design review  
**Evidence basis:** Repository implementation, synthetic fixtures, unit tests, and GitHub Actions results. No live Active Directory experiment is represented in this analysis.

## 1. Executive assessment

IdentityStrike now has a usable, dependency-free Python processing foundation for a controlled study of identity context in security-event investigation. It can validate and normalise event records, correlate events through explicit shared identity attributes, enrich correlated records from a directory snapshot, inspect direct group-membership chains to researcher-designated groups, calculate binary classification metrics, and create SHA-256 provenance manifests for experiment artifacts.

The implementation is suitable for the next stage of laboratory integration and controlled data collection. It is not yet evidence that identity enrichment improves detection. That question remains empirical and must be answered using equivalent scenario evidence, independently prepared ground truth, and measured analyst outcomes.

## 2. Implemented analytical pipeline

| Stage | Implementation | Output / decision boundary |
|---|---|---|
| Event intake | JSONL reader and event schema validation | Rejects malformed or structurally incomplete records; skips blank/comment lines |
| Time handling | Timezone-aware timestamp parsing and UTC normalisation | Prevents naive timestamps from silently entering time-based analysis |
| Correlation | Shared-identity-key, time-bounded grouping | Indicates association, not causation or maliciousness |
| Identity enrichment | SID-first, GUID-second, unique domain-qualified account-name matching | Adds snapshot context and records match provenance/limitations |
| Membership analysis | Directed traversal of direct `member_of` relationships | Reports membership-chain reachability to explicitly named group targets |
| Evaluation | Strict scenario-ID matching and binary confusion-matrix metrics | Calculates accuracy, precision, recall, F1, and TP/FP/FN/TN |
| Statistical comparison | Paired class-stratified bootstrap | Provides descriptive condition-level intervals and paired metric differences, not significance tests |
| Provenance | Run manifest with file sizes and SHA-256 hashes | Supports later integrity checking; does not prove collection authenticity |

The design uses JSONL to keep event and identity records inspectable and stream-friendly. Core processing has no third-party runtime dependencies. Windows collection scripts are kept separate from the cross-platform Python processing layer.

## 3. Research design assessment

The A/B/C comparison is a reasonable way to isolate incremental investigative context, provided the experimental controls are followed:

- **A — Event-only:** analysts receive event evidence without correlation or directory relationship enrichment.
- **B — Correlation:** analysts receive the same underlying event evidence with the predeclared correlation output.
- **C — Identity-enriched:** analysts receive the correlated evidence plus the permitted directory context and membership-chain output.

The comparison is only interpretable if the underlying scenario evidence, scenario IDs, ground-truth labels, and scoring rules are equivalent across conditions. Analyst order should be counterbalanced where feasible, and analysts should not see ground truth before recording their findings.

The current evaluation function expects one binary prediction per scenario. It therefore supports scenario-level classification metrics, not event-level detection quality, multi-label attribution, or severity calibration. Investigation time and completeness must be captured separately using the analyst worksheet rather than inferred from precision or F1.

## 4. Strengths

1. **Explicit evidence boundaries:** correlation and membership reachability are documented as limited analytical claims.
2. **Traceable identity matching:** enrichment records the method used to associate an event identity with a snapshot object.
3. **Fail-closed evaluation inputs:** duplicate or mismatched scenario IDs are rejected instead of silently skewing scores.
4. **Read-only collection intent:** the Windows collectors are designed to read logs and directory objects without changing audit policy, AD objects, or transmitting evidence.
5. **Privacy-aware handling:** raw evidence is excluded from source control, and the manifest avoids embedding file contents or absolute paths.
6. **Reproducible software checks:** automated tests run on Python 3.10, 3.11, 3.12, and 3.13.

## 5. Material limitations and threats to validity

### Technical coverage

- The graph models direct group membership only. It does not compute effective permissions or model ACL abuse paths, trusts, GPO effects, delegation, active sessions, local group membership, or access to specific resources.
- Native EVTX parsing and comprehensive event-specific field mapping are not implemented; the Windows collector maps only selected common identity fields and preserves named EventData.
- The Windows event and AD snapshot collectors have not yet been validated in a functioning IdentityStrike domain lab.
- The evaluation code assumes binary scenario-level labels. Bootstrap intervals are descriptive only; confirmatory paired tests and power analysis are not implemented.
- The current framework does not automate scenario execution, analyst blinding, timing, or condition-specific evidence packaging.

### Research validity

- **Telemetry coverage:** missing or disabled auditing can make an activity invisible.
- **Snapshot timing:** a directory snapshot may not represent identity state at the time an event occurred.
- **Label leakage:** if Condition C exposes information used to define ground truth, measured performance may be inflated.
- **Scenario selection:** a narrow or artificially easy scenario set can overstate general usefulness.
- **Analyst effects:** experience, fatigue, learning, and condition order can influence time and accuracy.
- **Correlation ambiguity:** shared account, SID, host, or time proximity can reflect benign activity.
- **Membership interpretation:** nested group membership alone does not prove that an identity can exercise effective access to a protected resource.

These limitations should be carried into the final report, not treated as footnotes.

## 6. Verification performed

The GitHub Actions workflow completed successfully for the latest implementation commit on all four configured Python versions: 3.10, 3.11, 3.12, and 3.13. Unit and CLI integration tests cover event normalisation and validation, correlation windows, related identity references, identity enrichment, membership-chain traversal, binary metrics, paired bootstrap comparisons, and run-manifest generation.

This establishes that the tested software paths execute under the supported Python versions. It does not validate PowerShell collector behaviour on the user's Windows lab, correctness against every Windows event schema, or the research hypothesis.

## 7. Conclusions justified now

The following conclusions are supported by the current repository evidence:

- A reproducible software foundation for processing structured Windows security-event records and AD snapshot data has been implemented.
- The code can add documented directory-snapshot context to event correlations and can identify explicitly configured group-membership chains.
- The framework includes scenario-level binary evaluation, paired bootstrap uncertainty summaries, and artifact-integrity manifest generation.
- The implementation test matrix status is tracked by the latest GitHub Actions run linked from the repository. A green matrix verifies the Python paths only; it does not validate PowerShell collection in the target lab.

The following conclusion is **not** supported yet:

> Active Directory identity enrichment improves detection accuracy, reduces investigation time, or produces more complete investigations.

That claim requires measured results from the controlled A/B/C experiment.

## 8. Remaining work before empirical completion

1. Complete and validate the Windows Server 2022 domain-controller VM and Windows 11 domain-joined workstation.
2. Configure and document the isolated lab, time synchronisation, and required audit policy.
3. Execute and verify the read-only Windows event and AD snapshot collectors.
4. Define and freeze a balanced set of benign and relevant identity scenarios.
5. Independently record ground truth and confirm that analysts cannot see it during investigation.
6. Prepare equivalent A/B/C evidence packages from the same scenario runs.
7. Record findings, evidence references, completeness scores, and investigation time.
8. Evaluate results, inspect errors and missing telemetry, and report uncertainty and limitations.

## 9. Overall status

**Software foundation:** implemented and automated tests passing.  
**Collector validation in the target lab:** pending.  
**Controlled A/B/C experiment:** pending.  
**Empirical research conclusion:** not yet available.

IdentityStrike should therefore be presented as an implemented research prototype awaiting laboratory validation, not as a completed empirical study or production-ready detection platform.
