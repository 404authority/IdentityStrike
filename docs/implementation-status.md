# Implementation status

**Version:** 0.1.0 prototype foundation  
**Status:** Processing framework and read-only Windows/AD collectors implemented; lab integration pending.

## Implemented in this branch

- JSON Lines input/output helpers.
- Conservative event validation and UTC timestamp normalisation.
- Explainable shared-identity event grouping with a configurable time window.
- Directory-snapshot enrichment using SID-first matching, then object GUID, then unique domain-qualified account name.
- Command-line entry points for validation, correlation and enrichment.
- Synthetic example fixtures and automated unit tests.
- Read-only Windows Security Event Log collector.
- Read-only Active Directory snapshot collector for users, groups, computers, and direct group membership.
- Collection and evidence-handling documentation.

## Not yet implemented or validated

- Execution of Windows and AD collectors against the IdentityStrike virtual laboratory.
- Native EVTX parsing or Windows Event Log event-specific field mapping.
- BloodHound ingestion, effective-permission modelling, or attack-path computation.
- Formal evaluation metrics and experiment-run orchestration.
- End-to-end validation against the IdentityStrike virtual laboratory.

## Evidence boundary

The example data is synthetic. Passing automated tests establishes expected behaviour of the prototype functions only; it does not establish detection effectiveness or research conclusions. The AD collector is not yet lab-validated. Real lab integration and experimental validation remain required.
