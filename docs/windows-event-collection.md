# Windows Security event collection

The `scripts/Collect-SecurityEvents.ps1` script exports selected records from the **local** Windows Security event log to JSON Lines. It is read-only: it does not enable auditing, change policy, clear logs, or transmit data.

## Requirements

- Windows PowerShell 5.1 or PowerShell 7 on Windows.
- Permission to read the local Security log (an elevated shell may be required).
- An approved laboratory collection window.

## Example

Run PowerShell as administrator on an authorised lab host:

```powershell
.\scripts\Collect-SecurityEvents.ps1 -Since (Get-Date).AddHours(-6) -OutputPath .\evidence\security-events.jsonl
```

To select a subset:

```powershell
.\scripts\Collect-SecurityEvents.ps1 -Since (Get-Date).AddDays(-1) -EventId 4624,4625,4672 -OutputPath .\evidence\auth-events.jsonl
```

## Output and normalisation

Each JSONL record retains the named raw `event_data` fields and includes an acquisition envelope: stable local record reference, UTC timestamp, host, event ID, channel, provider, record ID, and collection metadata.

The collector also makes conservative common-field mappings into the shared IdentityStrike structure:

- `subject`: `SubjectUserSid`, `SubjectUserName`, and `SubjectDomainName`, when present.
- `target`: common `TargetUserSid` / `TargetSid`, `TargetUserName`, and domain fields, when present.
- `related_identities`: `MemberSid` and `MemberName`, when present (notably relevant to group-membership change records).
- `activity`: a coarse event-ID category/action label for the currently selected event IDs.

These are candidate mappings, not a complete Windows event schema. Field availability and meaning vary by event ID, provider, operating-system version, and event context. The original named EventData remains authoritative for review. Do not infer a successful action, malicious intent, or effective privilege solely from a coarse label. Validate mappings against actual lab events before research use.

After collection, the JSONL file can be passed to `identitystrike validate-events`. Events with common identity fields can then be considered by `correlate`; records without explicit usable identity keys will not be correlated.

## Limitations and privacy

- Local log only; no remote collection or offline EVTX parsing.
- Does not configure audit policy or guarantee requested events exist.
- The collector has not yet been validated against the user's final AD lab configuration.
- Events may contain usernames, SIDs, hostnames, IP addresses, and authentication metadata. Keep raw exports in encrypted private evidence storage, not public GitHub.
- An empty result does not prove that an activity did not occur. Collection success does not demonstrate detection effectiveness.
