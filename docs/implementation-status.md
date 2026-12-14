# Implementation status

**Version:** 0.3.0 research prototype  
**Status:** Core processing, read-only collectors, membership-chain analysis, and binary evaluation implemented; laboratory and empirical validation pending.

## Implemented

- JSON Lines input/output and SHA-256 helper.
- Event validation and UTC timestamp normalisation.
- Explainable time-bounded event correlation.
- SID-first, GUID-second, unique domain-qualified account-name enrichment; ambiguous duplicate SIDs/GUIDs are rejected.
- Related-identity event references can participate in correlation and enrichment.
- Read-only Windows Security Event Log collector.
- Read-only AD snapshot collector for users, groups, computers, and direct memberships.
- Membership-chain traversal to researcher-designated group targets.
- Binary evaluation metrics: confusion matrix, accuracy, precision, recall, and F1.
- Paired, class-stratified bootstrap confidence intervals and pairwise A/B/C metric differences.
- Experiment run manifests with SHA-256 artifact hashes, UTC timestamp, condition, software version, and privacy-conscious path handling.
- Analyst worksheet and predeclared completeness-scoring rubric for A/B/C runs.
- Synthetic fixtures and executable in-memory pipeline demonstration.
- Automated unit/CLI tests, CI workflow, evidence-handling, statistical analysis, and methodology documentation.

## Not yet implemented or validated

- Execution and verification of collectors in the IdentityStrike Windows Server/Windows 11 domain lab; see the [lab deployment runbook](lab-deployment-and-audit-baseline.md).
- Native EVTX parsing and comprehensive event-specific field mapping; the Windows collector currently applies only conservative common-field mappings and preserves raw EventData.
- Effective-permission and ACL analysis, trusts, GPOs, delegation, sessions, and resource access modelling.
- Full attack-path analysis; current graph output is membership-chain reachability only.
- Confirmatory paired significance tests, power analysis, and automated experiment-run orchestration.
- Empirical comparison of Conditions A, B, and C using independently collected lab data.

## Evidence boundary

Synthetic unit tests validate code behaviour, not detection effectiveness. The AD collector and Windows collector have not been run against the lab in this repository workflow. No empirical research conclusion or claim of improved detection is justified until the controlled experiment is executed and independently scored.


## Newly added reproducibility controls

The `record-run` command creates a manifest for explicitly supplied files. It records file basenames, sizes, and SHA-256 digests, but not file contents or absolute paths. The analyst worksheet provides a consistent per-scenario record and completeness rubric. These controls improve traceability; they do not prove artifact authenticity, enforce identical evidence across conditions, or establish ground truth.

See [experiment run manifest](experiment-run-manifest.md) and [analyst worksheet](../experiments/analyst-worksheet-and-scoring.md).
