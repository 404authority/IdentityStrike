#requires -Modules ActiveDirectory
<#
.SYNOPSIS
  Exports a minimal, read-only Active Directory identity and direct-membership snapshot.
.DESCRIPTION
  Writes identities.jsonl, relationships.jsonl, and snapshot.json to a local directory.
  Does not modify AD, change audit policy, collect credentials, or transmit data.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)]
    [ValidateNotNullOrEmpty()]
    [string]$OutputDirectory,
    [string]$Server,
    [string]$SearchBase
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
Import-Module ActiveDirectory -ErrorAction Stop
$domainArgs = @{}
if ($Server) { $domainArgs.Server = $Server }
$domain = Get-ADDomain @domainArgs
if (-not (Test-Path -LiteralPath $OutputDirectory)) {
    New-Item -ItemType Directory -Path $OutputDirectory -Force | Out-Null
}
$OutputDirectory = (Resolve-Path -LiteralPath $OutputDirectory).Path

function Write-JsonLines {
    param([string]$Path, [object[]]$Records)
    $encoding = New-Object System.Text.UTF8Encoding($false)
    $writer = New-Object System.IO.StreamWriter($Path, $false, $encoding)
    try {
        foreach ($record in $Records) {
            $writer.WriteLine(($record | ConvertTo-Json -Depth 6 -Compress))
        }
    } finally { $writer.Dispose() }
}

$common = @{}
if ($Server) { $common.Server = $Server }
if ($SearchBase) { $common.SearchBase = $SearchBase }
$snapshotId = 'ad-' + [guid]::NewGuid().ToString()
$collectedAt = [DateTime]::UtcNow.ToString('o')
$identityRecords = New-Object System.Collections.Generic.List[object]
$relationships = New-Object System.Collections.Generic.List[object]
$sidToIdentity = @{}

$users = @(Get-ADUser -Filter * @common -Properties Enabled,ObjectGUID,SID,SamAccountName,UserPrincipalName)
$groups = @(Get-ADGroup -Filter * @common -Properties ObjectGUID,SID,SamAccountName,GroupCategory,GroupScope)
$computers = @(Get-ADComputer -Filter * @common -Properties Enabled,ObjectGUID,SID,SamAccountName)

foreach ($item in @($users) + @($groups) + @($computers)) {
    if (-not $item.SID -or -not $item.ObjectGUID) { continue }
    $sid = $item.SID.Value
    $guid = $item.ObjectGUID.Guid.ToString()
    $type = if ($item.objectClass -contains 'group') { 'group' } elseif ($item.objectClass -contains 'computer') { 'computer' } else { 'user' }
    $identityId = 'ad-' + $guid.ToLowerInvariant()
    $record = [ordered]@{
        identity_id = $identityId
        object_guid = $guid
        object_sid = $sid
        account_name = [string]$item.SamAccountName
        domain = [string]$domain.DNSRoot
        object_type = $type
        enabled = if ($type -eq 'group') { $null } else { [bool]$item.Enabled }
        snapshot_id = $snapshotId
        collected_at_utc = $collectedAt
        source = 'ActiveDirectory PowerShell module; read-only query'
    }
    $identityRecords.Add($record)
    $sidToIdentity[$sid] = $identityId
}

foreach ($group in $groups) {
    if (-not $group.SID -or -not $group.ObjectGUID) { continue }
    $groupIdentityId = 'ad-' + $group.ObjectGUID.Guid.ToString().ToLowerInvariant()
    $members = @(Get-ADGroupMember -Identity $group.DistinguishedName @domainArgs)
    foreach ($member in $members) {
        if (-not $member.SID) { continue }
        $memberSid = $member.SID.Value
        if (-not $sidToIdentity.ContainsKey($memberSid)) { continue }
        $memberIdentityId = $sidToIdentity[$memberSid]
        $relationships.Add([ordered]@{
            relationship_id = ('rel-' + $memberIdentityId + '-' + $groupIdentityId)
            source_identity_id = $memberIdentityId
            relationship_type = 'member_of'
            target_identity_id = $groupIdentityId
            source = 'ActiveDirectory direct group membership'
            directory_snapshot_id = $snapshotId
            collected_at_utc = $collectedAt
        })
    }
}

Write-JsonLines -Path (Join-Path $OutputDirectory 'identities.jsonl') -Records @($identityRecords)
Write-JsonLines -Path (Join-Path $OutputDirectory 'relationships.jsonl') -Records @($relationships)
$metadata = [ordered]@{
    snapshot_id = $snapshotId
    collected_at_utc = $collectedAt
    domain_dns_name = [string]$domain.DNSRoot
    domain_sid = [string]$domain.DomainSID.Value
    collector = 'Export-ADSnapshot.ps1'
    collector_mode = 'read_only'
    scope_search_base = $SearchBase
    identity_count = $identityRecords.Count
    direct_membership_count = $relationships.Count
    files = @('identities.jsonl','relationships.jsonl')
    limitations = @(
        'Only users, groups, computers, and direct group memberships are exported.',
        'Foreign security principals and unresolved members are omitted from relationship output.',
        'This snapshot represents collection-time state, not necessarily state at event time.',
        'No permissions, ACLs, trusts, GPOs, or attack paths are calculated.'
    )
}
$metadata | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $OutputDirectory 'snapshot.json') -Encoding UTF8
Write-Host "Snapshot: $snapshotId"
Write-Host "Identities: $($identityRecords.Count)"
Write-Host "Direct memberships: $($relationships.Count)"
Write-Host "Output: $OutputDirectory"
Write-Warning 'Treat these files as sensitive identity metadata. Keep them out of Git and transfer only through approved encrypted storage.'
