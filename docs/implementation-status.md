# Implementation status

**Version:** 0.1.0 prototype foundation  
**Status:** Initial local-processing framework; laboratory integration pending.

## Implemented in this branch

- JSON Lines input/output helpers.
- Conservative event validation and UTC timestamp normalisation.
- Explainable shared-identity event grouping with a configurable time window.
- Directory-snapshot enrichment using SID-first matching, then object GUID, then unique domain-qualified account name.
- Command-line entry points for validation, correlation and enrichment.
- Synthetic example fixtures and automated unit tests.

## Not yet implemented or validated

- Native EVTX parsing or Windows Event Log collection.
- LDAP/Active Directory collection.
- BloodHound ingestion or attack-path computation.
- Windows event-specific field extraction and mapping.
- Formal evaluation metrics and experiment-run orchestration.
- End-to-end validation against the IdentityStrike virtual laboratory.

## Evidence boundary

The example data is synthetic. Passing tests establish expected behaviour of the prototype functions only; they do not establish detection effectiveness or research conclusions. Real lab integration and experimental validation remain required.
