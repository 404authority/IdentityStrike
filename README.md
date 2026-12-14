# IdentityStrike

### Measuring the Value of Active Directory Identity Context in Security Alert Investigation

**An independent cybersecurity research project by 404authority**

![Status](https://img.shields.io/badge/Status-Research%20in%20Progress-blue)
![Domain](https://img.shields.io/badge/Domain-Identity%20Security-purple)
![Focus](https://img.shields.io/badge/Focus-Detection%20%26%20Investigation-orange)
![Platform](https://img.shields.io/badge/Platform-Microsoft%20Active%20Directory-lightgrey)

## Overview

IdentityStrike is an experimental cybersecurity research project investigating whether incorporating Active Directory (AD) identity context into correlated security-event evidence improves the identification and investigation of controlled identity-based attack activities.

Security events are often investigated individually or correlated using basic attributes such as timestamps, accounts, hosts, and event identifiers. However, these records may not fully explain the relationships between identities, their permissions, and their potential access to privileged resources.

This research examines whether adding documented identity relationships and calculated attack-path context provides meaningful investigative value beyond event-level analysis and conventional event correlation.

The goal is not simply to build another security monitoring tool. It is to conduct a controlled, evidence-based comparison of different investigation approaches and determine where identity context helps, where it does not, and what limitations remain.

## Primary Research Question

**Does enriching correlated security-event evidence with Active Directory identity context improve the identification and investigation of controlled identity-based attack sequences?**

### Supporting Research Questions

- What investigative information can be obtained from individual security events?
- How much additional context can conventional event correlation provide?
- Does Active Directory identity relationship information improve the interpretation of correlated security events?
- Does identity-context enrichment improve investigation accuracy, completeness, or efficiency?
- What limitations, false positives, and telemetry gaps affect the usefulness of identity-context enrichment?

## Experimental Approach

The study will compare three investigation conditions using controlled laboratory scenarios and independently recorded ground truth.

| Condition | Investigation approach |
|---|---|
| **A — Event-based** | Investigate individual security events without cross-event correlation or identity graph context. |
| **B — Correlation-based** | Correlate related security events using documented attributes such as timestamps, accounts, hosts, and other available identifiers. |
| **C — Identity-enriched** | Use correlated security-event evidence enriched with relevant Active Directory identity relationships and calculated attack-path context. |

The conditions will be evaluated against equivalent underlying experimental activity wherever possible.

The comparison will determine whether Condition C provides measurable improvements over Conditions A and B. Improvement will not be assumed in advance.

## Research Methodology

The project will use a controlled experimental methodology within an isolated virtual laboratory.

The proposed research process includes:

1. Establishing a controlled Active Directory environment.
2. Defining repeatable identity-related activity scenarios and benign comparison activities.
3. Collecting relevant Windows security and endpoint telemetry.
4. Recording Active Directory identity relationships and permissions.
5. Preparing independently documented ground truth for each experiment.
6. Evaluating the same experimental evidence under the three investigation conditions.
7. Comparing the resulting findings using defined evaluation criteria.

### Evaluation Criteria

The research will consider:

- **Precision:** The proportion of identified findings that are correct.
- **Recall:** The proportion of relevant ground-truth activities identified.
- **F1-score:** The harmonic mean of precision and recall.
- **Detection latency:** The time taken to identify relevant activity.
- **Investigation completeness:** Whether the investigation correctly identifies relevant identities, systems, relationships, and supporting evidence.
- **Evidence quality:** Whether conclusions are supported by traceable evidence and appropriate limitations.

The exact evaluation units, scoring rules, and experimental procedures will be documented before results are interpreted.

## Planned Technical Environment

The following technologies are being considered for the research laboratory and analysis workflow.

| Technology | Intended role |
|---|---|
| Microsoft Windows Server | Active Directory domain services and authentication |
| Windows 11 | Domain-joined endpoint for controlled activity |
| Kali Linux | Security analysis and controlled testing |
| BloodHound CE | Active Directory relationship analysis |
| Wazuh | Security monitoring and event collection |
| Sysmon | Endpoint telemetry |
| Python | Data processing and analytical development |
| NetworkX | Graph representation and relationship analysis |
| Pandas | Experimental data processing |
| Matplotlib | Research visualisation |

Tool selection and configuration will be validated during laboratory implementation. Inclusion in this list does not imply that a tool has already been installed or evaluated.

## Research Data and Evidence

The research will distinguish between:

- **Observed evidence:** Information directly recorded by the laboratory, such as authentication events, account changes, and process activity.
- **Derived information:** Results calculated from observed evidence, such as event correlations and identity relationship paths.
- **Unknown information:** Facts that cannot be established from the available telemetry.

Experimental findings will be traceable to their supporting evidence. Missing telemetry, alternative explanations, collection limitations, and uncertainty will be documented rather than concealed.

Only synthetic identities and researcher-controlled laboratory data will be used. Sensitive raw logs and unredacted evidence will not be published in the public repository.

## Repository Structure

```text
IdentityStrike/
├── README.md
├── research/
│   ├── 01-research-proposal.md
│   ├── 02-literature-review.md
│   ├── 03-critical-paper-analysis.md
│   ├── 04-research-direction.md
│   ├── 05-data-collection-and-inference-boundaries.md
│   └── 06-experimental-data-model.md
├── documentation/
│   ├── event-data-schema.md
│   ├── lab-architecture.md
│   └── windows-event-catalog.md
├── experiments/
│   ├── experiment-register.md
│   └── scenario-design.md
└── evidence/
```

Additional implementation and analysis directories may be introduced as the research develops.

## Research Status

**Current stage: Research design and preparation.**

The current work focuses on establishing the research question, reviewing relevant literature, defining experimental conditions, documenting data requirements, and designing repeatable scenarios.

The laboratory has not yet been implemented, and no experimental results or performance claims are being presented.

Research conclusions will only be drawn from completed experiments and documented evidence.

## Scope, Ethics, and Safety

- All experiments will take place in an isolated, researcher-controlled virtual environment.
- Synthetic accounts, credentials, and organizational data will be used.
- No testing against third-party or production environments is intended.
- Experimental activity will be controlled, documented, and reproducible.
- Existing security tools and research will be acknowledged appropriately.
- The project will not claim that an observed event, alert, or calculated relationship independently proves malicious activity or account compromise.

## Research Documentation

The `research/` directory contains the developing research proposal, literature review, critical paper analysis, research direction, data collection boundaries, and experimental data model.

The `documentation/` directory contains technical reference material, including the proposed laboratory architecture, event data schema, and Windows event catalog.

The `experiments/` directory contains the experiment register and scenario designs. Experimental evidence and findings will be added as the laboratory work progresses.

## Software implementation

An initial Python processing prototype is being developed on the
[`implementation-foundation` branch](https://github.com/404authority/IdentityStrike/tree/implementation-foundation).
It provides event validation, UTC normalisation, explainable event correlation,
and directory-snapshot enrichment, with synthetic example records and unit tests.

See [README-IMPLEMENTATION.md](README-IMPLEMENTATION.md) and
[implementation status](docs/implementation-status.md) for setup instructions
and a precise statement of what has and has not been implemented. The prototype
does not yet collect native Windows logs or query Active Directory directly.

## Author

**404authority**

Independent cybersecurity research focused on identity security, security monitoring, and detection engineering.

---

*IdentityStrike is an independent experimental cybersecurity research project. All third-party tools, platforms, and technologies referenced retain their respective ownership and licensing.*


## Implementation prototype

The `implementation-foundation` branch contains a Python processing prototype and read-only Windows collectors. See [implementation status](docs/implementation-status.md) for what is implemented and what remains unvalidated.

### Current processing workflow

1. Validate and normalise event JSONL:
   ```powershell
   identitystrike validate-events data\examples\events.jsonl --output derived\events-normalised.jsonl
   ```
2. Correlate events by explicit shared identity keys within a bounded time window:
   ```powershell
   identitystrike correlate derived\events-normalised.jsonl --window-seconds 300 --output derived\correlations.jsonl
   ```
3. Enrich correlations with a directory snapshot:
   ```powershell
   identitystrike enrich --events derived\events-normalised.jsonl --correlations derived\correlations.jsonl --identities evidence\identities.jsonl --relationships evidence\relationships.jsonl --snapshot-id <snapshot-id> --output derived\enriched.jsonl
   ```
4. Optionally inspect membership chains to explicitly designated group targets:
   ```powershell
   identitystrike membership-paths --identities evidence\identities.jsonl --relationships evidence\relationships.jsonl --privileged-group-id <group-identity-id> --output derived\membership-paths.jsonl
   ```
5. Score predictions against independent ground truth:
   ```powershell
   identitystrike evaluate --predictions results\condition-c.jsonl --ground-truth experiment\ground-truth.jsonl --output results\condition-c-metrics.json
   ```

Install the project in a Python 3.10+ environment with `python -m pip install -e .`. Run tests with `python -m unittest discover -s tests -v`.

### Important research boundary

Membership chains are not full AD attack paths. The prototype does not model effective permissions, ACLs, trusts, GPOs, delegation, sessions, or resource access. Event correlation is an association, not proof of causality or maliciousness. The research remains in progress until the collectors are validated in the isolated lab and Conditions A, B, and C are evaluated against the same independently recorded ground truth.


### Experiment provenance

Create a run manifest after preparing the files used in an experiment:

```powershell
identitystrike record-run --condition B `
  --artifact event_input=derived\events-normalised.jsonl `
  --artifact correlations=derived\correlations.jsonl `
  --parameter window_seconds=300 `
  --notes "Synthetic workflow rehearsal" `
  --output private-evidence\run-manifest.json
```

The manifest records UTC creation time, a unique run ID, condition, software version, caller-supplied parameters, file basenames, sizes, and SHA-256 hashes. It deliberately omits absolute paths and file contents. Review even metadata before sharing it. See [the manifest guide](docs/experiment-run-manifest.md) and [analyst worksheet](experiments/analyst-worksheet-and-scoring.md).
