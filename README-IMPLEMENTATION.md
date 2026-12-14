# IdentityStrike implementation quick start

The repository now has an initial dependency-free Python prototype on the `implementation-foundation` branch.

## Requirements

- Python 3.10 or later
- No third-party runtime dependencies

## Run from a clone

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux/macOS:
source .venv/bin/activate
python -m pip install -e .
```

## Validate the synthetic events

```bash
identitystrike validate-events data/examples/events.jsonl --output build/normalised-events.jsonl
```

## Correlate events

```bash
identitystrike correlate build/normalised-events.jsonl --window-seconds 300 --output build/correlations.jsonl
```

## Enrich with a directory snapshot

```bash
identitystrike enrich \\
  --events build/normalised-events.jsonl \\
  --correlations build/correlations.jsonl \\
  --identities data/examples/identities.jsonl \\
  --relationships data/examples/relationships.jsonl \\
  --snapshot-id snapshot-example-001 \\
  --output build/enrichments.jsonl
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

See [implementation status](docs/implementation-status.md) for explicit scope boundaries. The example records are synthetic fixtures, not experimental evidence.
