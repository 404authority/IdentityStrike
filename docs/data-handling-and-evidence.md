# Data handling and evidence integrity

## Evidence classes
1. Raw acquisition: unmodified Windows event exports or directory snapshots.
2. Derived records: validated, normalised, correlated, or enriched copies.
3. Public fixtures: synthetic records used in tests and documentation.
4. Research outputs: aggregate metrics and interpretations tied to experiment runs.

Do not mix these classes without provenance. Never commit raw logs, client evidence, credentials, private keys, or personal data to the public repository.

## Minimum evidence manifest
Record an evidence ID, source host and source type, collector/version, UTC acquisition time and query period, scope, operator/authorisation reference, filename, size, SHA-256 digest, storage location/access restrictions, and every transformation with tool version and output digest.

## Integrity checks
```powershell
Get-FileHash .\evidence\security-events.jsonl -Algorithm SHA256
```
```bash
sha256sum evidence/security-events.jsonl
```

A matching hash supports file-integrity verification; it does not independently prove source authenticity, completeness, or truth. Follow the lab/engagement retention schedule and securely dispose of evidence when retention expires.
