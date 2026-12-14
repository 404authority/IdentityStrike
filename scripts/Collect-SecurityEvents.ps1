[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][datetime]$Since,
    [Parameter(Mandatory = $true)][string]$OutputPath,
    [int[]]$EventId = @(4624, 4625, 4648, 4672, 4720, 4728, 4729, 4732, 4733, 4738, 4768, 4769),
    [string]$LogName = "Security",
    [int]$MaxEvents = 10000
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"
if ($MaxEvents -lt 1) { throw "MaxEvents must be greater than zero." }
$parent = Split-Path -Parent $OutputPath
if ([string]::IsNullOrWhiteSpace($parent)) { $parent = "." }
if (-not (Test-Path -LiteralPath $parent)) { New-Item -ItemType Directory -Path $parent -Force | Out-Null }

# Read-only local collector: does not alter audit policy, clear logs, or transmit data.
$filter = @{ LogName = $LogName; StartTime = $Since; Id = $EventId }
$events = @(Get-WinEvent -FilterHashtable $filter -MaxEvents $MaxEvents -ErrorAction Stop)
$fullPath = [System.IO.Path]::GetFullPath($OutputPath)
$writer = [System.IO.StreamWriter]::new($fullPath, $false, [System.Text.UTF8Encoding]::new($false))
try {
    foreach ($event in ($events | Sort-Object TimeCreated, RecordId)) {
        [xml]$xml = $event.ToXml()
        $data = [ordered]@{}
        foreach ($node in @($xml.Event.EventData.Data)) {
            if ($null -ne $node -and $node.Name) {
                $key = [string]$node.Name
                $value = [string]$node.InnerText
                if ($data.Contains($key)) {
                    if ($data[$key] -isnot [System.Collections.IList]) { $data[$key] = @($data[$key]) }
                    $data[$key] += $value
                } else { $data[$key] = $value }
            }
        }
        $record = [ordered]@{
            event_record_id = "$($event.MachineName):$($event.LogName):$($event.RecordId)"
            event_source = "windows_event_log"
            timestamp_utc = $event.TimeCreated.ToUniversalTime().ToString("o")
            computer_name = [string]$event.MachineName
            event_id = [int]$event.Id
            level = [string]$event.LevelDisplayName
            channel = [string]$event.LogName
            provider = [string]$event.ProviderName
            record_id = [long]$event.RecordId
            event_data = $data
            collection = [ordered]@{ collector = "Collect-SecurityEvents.ps1"; collected_at_utc = [datetime]::UtcNow.ToString("o"); query_start_utc = $Since.ToUniversalTime().ToString("o"); requested_event_ids = $EventId }
        }
        $writer.WriteLine(($record | ConvertTo-Json -Depth 8 -Compress))
    }
} finally { $writer.Dispose() }
Write-Host "Exported $($events.Count) event(s) to $fullPath"
Write-Warning "Exports may contain sensitive identity and host metadata. Store securely; never commit raw evidence to GitHub."
