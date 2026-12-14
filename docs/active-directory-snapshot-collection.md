# Active Directory snapshot collection

## Purpose

The script at scripts/Export-ADSnapshot.ps1 collects a limited directory snapshot for Condition C enrichment. It queries users, groups, computers, and direct group membership edges using the Microsoft ActiveDirectory PowerShell module.

## Requirements

- Run on a domain-joined Windows host with the ActiveDirectory PowerShell module (normally RSAT or a domain controller).
- Use an account authorised to read the selected directory scope.
- Run only in the isolated IdentityStrike lab or another explicitly authorised environment.
- Choose a local output directory outside the Git repository.

## Example

```powershell
Import-Module ActiveDirectory
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\scripts\Export-ADSnapshot.ps1 -OutputDirectory 'E:\IdentityStrike-Evidence\snapshot-01'
```

Optional scope/server parameters:

```powershell
.\scripts\Export-ADSnapshot.ps1 -OutputDirectory 'E:\IdentityStrike-Evidence\snapshot-01' -Server 'dc01.lab.example' -SearchBase 'DC=lab,DC=example'
```

The script creates:
- identities.jsonl: stable identity IDs, object GUIDs/SIDs, account names, domain, object type, enabled state, and snapshot provenance.
- relationships.jsonl: direct member_of edges from member identity to group identity.
- snapshot.json: collection metadata, counts, scope, and limitations.

## Safety and interpretation

The script performs directory read operations only. It does not change AD objects, group membership, audit policy, or event logs. It does not collect passwords, password hashes, secrets, or authentication material, and it has no network upload function.

The output is still sensitive: account names, SIDs, GUIDs, domain names, and group relationships can reveal internal structure. Store it in approved encrypted evidence storage, restrict access, calculate a SHA-256 hash, and never commit live exports to the public repository.

Only direct group membership is recorded. Nested relationships can be traversed later by the analysis layer; this collector does not claim to calculate effective permissions or attack paths. Foreign security principals or members that cannot be resolved to exported user/group/computer objects are skipped. Collection-time directory state may differ from state when an event occurred.

## Validation status

The script is committed as an implementation component but has not yet been executed against the IdentityStrike lab. Validate it in the isolated domain before relying on its output.
