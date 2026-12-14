# Implementation status

**Version:** 0.2.0 research prototype  
**Status:** Core processing, read-only collectors, membership-chain analysis, and binary evaluation implemented; laboratory and empirical validation pending.

## Implemented

- JSON Lines input/output and SHA-256 helper.
- Event validation and UTC timestamp normalisation.
- Explainable time-bounded event correlation.
- SID-first, GUID-second, unique domain-qualified account-name enrichment.
- Read-only Windows Security Event Log collector.
- Read-only AD snapshot collector for users, groups, computers, and direct memberships.
- Membership-chain traversal to researcher-designated group targets.
- Binary evaluation metrics: confusion matrix, precision, recall, and F1.
- Synthetic fixtures, automated tests, CI workflow, evidence-handling and methodology documentation.

## Not yet implemented or validated

- Execution and verification of collectors in the IdentityStrike Windows Server/Windows 11 domain lab.
- Native EVTX parsing and comprehensive event-specific field mapping.
- Effective-permission and ACL analysis, trusts, GPOs, delegation, sessions, and resource access modelling.
- Full attack-path analysis; current graph output is membership-chain reachability only.
- Statistical confidence intervals, paired significance tests, and experiment-run orchestration.
- Empirical comparison of Conditions A, B, and C using independently collected lab data.

## Evidence boundary

Synthetic unit tests validate code behaviour, not detection effectiveness. The AD collector and Windows collector have not been run against the lab in this repository workflow. No empirical research conclusion or claim of improved detection is justified until the controlled experiment is executed and independently scored.
