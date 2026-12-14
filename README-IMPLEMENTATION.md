# IdentityStrike implementation quick start

IdentityStrike 0.3.0 is a dependency-free Python research prototype on the `implementation-foundation` branch.

## Requirements

- Python 3.10 or later
- Windows PowerShell for the collection scripts
- No third-party Python runtime dependencies

## Install

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e .
```

## Rehearse the processing pipeline with synthetic records

Run the complete in-memory example with `python examples/synthetic_pipeline_demo.py`; see [examples/README.md](examples/README.md).

These examples are invented fixtures, not evidence from a Windows system or research results.

### 1. Validate and normalise events

```powershell
identitystrike validate-events data\examples\events.jsonl --output build\events-normalised.jsonl
```

### 2. Correlate shared identity activity

```powershell
identitystrike correlate build\events-normalised.jsonl --window-seconds 300 --output build\correlations.jsonl
```

### 3. Enrich correlations from a directory snapshot

```powershell
identitystrike enrich --events build\events-normalised.jsonl --correlations build\correlations.jsonl --identities data\examples\identities.jsonl --relationships data\examples\relationships.jsonl --snapshot-id synthetic-snapshot-001 --output build\enrichments.jsonl
```

### 4. Inspect a selected membership chain

The sample relationship connects the synthetic Alice identity to the synthetic Domain Users group. This is a fixture demonstration, not a privileged-access claim.

```powershell
identitystrike membership-paths --identities data\examples\identities.jsonl --relationships data\examples\relationships.jsonl --target-group-id group-domain-users --max-depth 4 --output build\membership-paths.jsonl
```

### 5. Score a condition against independent ground truth

The prediction and ground-truth files must contain the same unique scenario IDs and boolean `relevant` labels.

```powershell
identitystrike evaluate --predictions results\condition-c.jsonl --ground-truth private-evidence\ground-truth.jsonl --output results\condition-c-metrics.json
```

### 6. Compare Conditions A, B, and C

```powershell
identitystrike compare --ground-truth private-evidence\ground-truth.jsonl --condition-a results\condition-a.jsonl --condition-b results\condition-b.jsonl --condition-c results\condition-c.jsonl --resamples 5000 --seed 2026 --output private-evidence\comparison.json
```

This produces condition metrics and paired class-stratified bootstrap confidence intervals for A vs B, A vs C, and B vs C. These are descriptive uncertainty intervals, not p-values or proof of equivalence. See [statistical comparison protocol](research/09-statistical-comparison-protocol.md).

### 7. Record provenance for an experiment run

```powershell
identitystrike record-run --condition C --artifact event_input=build\events-normalised.jsonl --artifact enrichments=build\enrichments.jsonl --parameter window_seconds=300 --output private-evidence\run-manifest.json
```

Review filenames, hashes, notes, and parameters before sharing a manifest. Metadata can itself be sensitive.

## Collect from an authorised Windows lab

The Windows Security collector is read-only and exports local selected events:

```powershell
.\scripts\Collect-SecurityEvents.ps1 -Since (Get-Date).AddHours(-6) -OutputPath .\private-evidence\security-events.jsonl
```

The AD snapshot collector requires the ActiveDirectory PowerShell module and authorised read access:

```powershell
.\scripts\Export-ADSnapshot.ps1 -OutputDirectory .\private-evidence\ad-snapshot
```

Both outputs contain sensitive identity or host metadata. Store them in encrypted private evidence storage and never commit raw exports. Read the [lab deployment runbook](docs/lab-deployment-and-audit-baseline.md), [Windows event collection](docs/windows-event-collection.md), [AD snapshot collection](docs/active-directory-snapshot-collection.md), and [data handling](docs/data-handling-and-evidence.md) before collecting.

## Run automated tests

```powershell
python -m unittest discover -s tests -v
```

## Research and implementation boundaries

- Event correlation is association, not causation or maliciousness.
- Membership-chain reachability is not a full AD attack path or proof of effective access.
- Common Windows event-field mappings are conservative; raw named EventData is retained and must be reviewed against the actual event version.
- The collectors still require validation in the completed Windows Server / Windows 11 lab.
- No empirical A/B/C result is included. Synthetic fixtures and automated tests are not experimental findings.

See [implementation status](docs/implementation-status.md) and [implementation analysis](research/08-implementation-analysis-and-validation-boundaries.md) for the complete scope boundary.
