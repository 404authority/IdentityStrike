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

## Output
Each JSONL record contains a local record reference, UTC timestamp, host, event ID, channel, provider, record ID, named EventData fields, and collection metadata. This is an acquisition envelope; event-specific semantic normalisation remains a separate step.

## Limitations and privacy
- Local log only; no remote collection or offline EVTX parsing.
- Does not configure audit policy or guarantee requested events exist.
- EventData fields vary by event ID and Windows version.
- Events may contain usernames, SIDs, hostnames, IP addresses, and authentication metadata. Keep raw exports in encrypted private evidence storage, not public GitHub.
- An empty result does not prove that an activity did not occur. Collection success does not demonstrate detection effectiveness.
