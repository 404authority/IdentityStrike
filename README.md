# IdentityStrike

### Measuring the Value of Active Directory Identity Context in Security Investigation

**Independent cybersecurity research project by 404authority**

![Status](https://img.shields.io/badge/Status-Research%20Prototype-orange)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Tests](https://img.shields.io/badge/CI-Python%203.10--3.13-success)
![Focus](https://img.shields.io/badge/Focus-Identity%20Security-purple)

## Overview

IdentityStrike investigates whether adding Active Directory (AD) identity context to correlated Windows security-event evidence improves the accuracy, completeness, or efficiency of controlled identity-activity investigations.

The project is both a research study and a reproducible software prototype. It is not presented as a production SIEM, an automated attack detector, or a complete AD attack-path engine.

## Research question

**Does enriching correlated security-event evidence with Active Directory identity context improve the identification and investigation of controlled identity-based activity?**

The research does not assume that identity enrichment is always beneficial. Additional context may improve interpretation, add little value, or create misleading associations. The study is designed to measure those outcomes using controlled scenarios and independently recorded ground truth.

## Experimental conditions

| Condition | Investigator receives |
|---|---|
| **A — Event-only** | Individual security-event records without cross-event correlation or directory relationship enrichment. |
| **B — Correlated** | The same event evidence with documented time-bounded identity correlations. |
| **C — Identity-enriched** | The same event evidence and correlations, with relevant AD identity and relationship context. |

The same underlying scenario evidence, scenario identifiers, ground-truth labels, and scoring rules must be used across conditions. Evidence availability and deviations must be recorded.

## Current implementation

The `implementation-foundation` branch contains version **0.3.0** of the Python research prototype.

| Component | Current capability |
|---|---|
| Event processing | JSONL validation and timezone-aware UTC normalisation |
| Correlation | Time-bounded grouping using explicit SID and domain-qualified account keys, including related identities |
| Directory enrichment | SID-first, GUID-second, unique domain-qualified account-name matching with match provenance |
| Membership analysis | Traverses direct AD group-membership edges to researcher-designated targets |
| Evaluation | Confusion matrix, accuracy, precision, recall, and F1 |
| Statistical comparison | Paired class-stratified bootstrap confidence intervals and pairwise A/B/C metric differences |
| Provenance | SHA-256 artifact hashes, run IDs, timestamps, condition labels, and parameters |
| Windows collection | Read-only local Security event export with conservative common-field mapping |
| AD collection | Read-only export of users, groups, computers, and direct group memberships |

The Windows collector preserves original named EventData fields. Its common-field mapping is intentionally conservative and requires validation against actual event versions in the lab.

## Quick start

Requirements: Python 3.10 or later. No third-party Python runtime dependencies.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m unittest discover -s tests -v
```

A complete synthetic processing walkthrough is in [README-IMPLEMENTATION.md](README-IMPLEMENTATION.md) and can be executed with `python examples/synthetic_pipeline_demo.py`.

## Core command-line workflow

Validate and normalise event records:

```powershell
identitystrike validate-events data\examples\events.jsonl --output build\events-normalised.jsonl
```

Correlate events:

```powershell
identitystrike correlate build\events-normalised.jsonl --window-seconds 300 --output build\correlations.jsonl
```

Enrich with a directory snapshot:

```powershell
identitystrike enrich --events build\events-normalised.jsonl --correlations build\correlations.jsonl --identities evidence\identities.jsonl --relationships evidence\relationships.jsonl --snapshot-id <snapshot-id> --output build\enrichments.jsonl
```

Compare all three conditions against the same independent ground truth:

```powershell
identitystrike compare --ground-truth private-evidence\ground-truth.jsonl --condition-a results\condition-a.jsonl --condition-b results\condition-b.jsonl --condition-c results\condition-c.jsonl --resamples 5000 --seed 2026 --output private-evidence\comparison.json
```

The comparison reports descriptive paired bootstrap intervals. It does not calculate p-values or prove equivalence. See [evaluation input format](docs/evaluation-input-format.md) and [statistical comparison protocol](research/09-statistical-comparison-protocol.md).

## Repository structure

```text
IdentityStrike/
├── src/identitystrike/       # Python processing and analysis package
├── tests/                    # Unit and CLI integration tests
├── examples/                 # Synthetic in-memory pipeline walkthrough
├── scripts/                  # Read-only Windows collection scripts
├── data/examples/             # Synthetic JSONL fixtures only
├── documentation/             # Event schema, lab architecture, event catalog
├── docs/                      # Collection, evaluation, privacy, implementation guides
├── experiments/               # Scenario design and analyst scoring worksheet
└── research/                  # Proposal, literature, methodology, analysis protocols
```

## Laboratory collection

The repository includes two PowerShell collectors:

- `scripts/Collect-SecurityEvents.ps1`: reads selected events from the local Windows Security log.
- `scripts/Export-ADSnapshot.ps1`: reads AD users, groups, computers, and direct group memberships using the ActiveDirectory module.

They are designed to be read-only. They have not yet been validated against the completed IdentityStrike domain lab. Follow the [lab deployment runbook](docs/lab-deployment-and-audit-baseline.md), [Windows event collection guide](docs/windows-event-collection.md), [AD snapshot guide](docs/active-directory-snapshot-collection.md), and [evidence-handling guide](docs/data-handling-and-evidence.md) before use.

**Never commit raw Security logs, AD snapshots, real account names, or unredacted laboratory evidence.** Store authorised evidence in encrypted private storage.

## Important technical boundaries

- Event correlation indicates an association; it does not establish causation, compromise, or malicious intent.
- Group-membership reachability is not proof of effective permissions, exploitability, or a viable attack path.
- The current graph does not model ACLs, trusts, GPOs, delegation, sessions, local group membership, or resource permissions.
- Native EVTX parsing and comprehensive event-specific field mapping are not implemented.
- Bootstrap confidence intervals are descriptive uncertainty summaries, not significance tests.
- Synthetic fixtures and automated tests validate software behaviour; they are not experimental findings.

## Research status

**Software foundation:** Implemented  |  **Empirical validation:** Pending

Automated tests currently pass on Python 3.10, 3.11, 3.12, and 3.13. The collectors still need to be exercised in the completed Windows Server / Windows 11 AD lab. The controlled A/B/C experiment must then be run and independently scored.

No claim that Condition C improves detection is made until those measurements exist.

See [implementation status](docs/implementation-status.md) and [implementation analysis](research/08-implementation-analysis-and-validation-boundaries.md).

## Author

**404authority** — independent cybersecurity research in identity security, detection engineering, and security monitoring.

---

*IdentityStrike is an independent research project. Third-party products and technologies retain their respective ownership and licensing.*
