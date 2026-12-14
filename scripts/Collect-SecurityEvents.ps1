[CmdletBinding()]
param(
 [Parameter(Mandatory=$true)][datetime]$Since,
 [Parameter(Mandatory=$true)][string]$OutputPath,
 [int[]]$EventId=@(4624,4625,4648,4672,4720,4728,4729,4732,4733,4738,4768,4769),
 [string]$LogName="Security",
 [int]$MaxEvents=10000
)
Set-StrictMode -Version Latest
$ErrorActionPreference="Stop"
if($MaxEvents -lt 1){throw "MaxEvents must be greater than zero."}
$parent=Split-Path -Parent $OutputPath
if([string]::IsNullOrWhiteSpace($parent)){$parent="."}
if(-not(Test-Path -LiteralPath $parent)){New-Item -ItemType Directory -Path $parent -Force|Out-Null}
# Read-only local collector. It does not alter audit policy, clear logs, or transmit data.
$filter=@{LogName=$LogName;StartTime=$Since;Id=$EventId}
try {
 $events=@(Get-WinEvent -FilterHashtable $filter -MaxEvents $MaxEvents -ErrorAction Stop)
} catch {
 if($_.FullyQualifiedErrorId -match 'NoMatchingEventsFound' -or $_.Exception.Message -match 'No events were found'){
  $events=@()
 } else {
  throw
 }
}

function Get-EventValue {
 param([System.Collections.IDictionary]$Data,[string[]]$Names)
 foreach($name in $Names){
  if($Data.Contains($name)){
   $value=$Data[$name]
   if($null -ne $value -and -not [string]::IsNullOrWhiteSpace([string]$value) -and [string]$value -ne '-'){
    return [string]$value
   }
  }
 }
 return $null
}
function New-IdentityReference {
 param([string]$Sid,[string]$Name,[string]$Domain)
 $reference=[ordered]@{}
 if(-not [string]::IsNullOrWhiteSpace($Sid)){$reference.account_sid=$Sid}
 if(-not [string]::IsNullOrWhiteSpace($Name)){$reference.account_name=$Name}
 if(-not [string]::IsNullOrWhiteSpace($Domain)){$reference.domain=$Domain}
 if($reference.Count -eq 0){return $null}
 return $reference
}
$fullPath=[System.IO.Path]::GetFullPath($OutputPath)
$writer=[System.IO.StreamWriter]::new($fullPath,$false,[System.Text.UTF8Encoding]::new($false))
try {
 foreach($event in ($events|Sort-Object TimeCreated,RecordId)){
  [xml]$xml=$event.ToXml()
  $data=[ordered]@{}
  foreach($node in @($xml.Event.EventData.Data)){
   if($null -ne $node -and $node.Name){
    $key=[string]$node.Name; $value=[string]$node.InnerText
    if($data.Contains($key)){
     if($data[$key] -isnot [System.Collections.IList]){$data[$key]=@($data[$key])}
     $data[$key]+=$value
    } else {$data[$key]=$value}
   }
  }
  $subject=New-IdentityReference -Sid (Get-EventValue $data @('SubjectUserSid')) -Name (Get-EventValue $data @('SubjectUserName')) -Domain (Get-EventValue $data @('SubjectDomainName'))
  $target=New-IdentityReference -Sid (Get-EventValue $data @('TargetUserSid','TargetSid')) -Name (Get-EventValue $data @('TargetUserName','NewTargetUserName')) -Domain (Get-EventValue $data @('TargetDomainName','NewTargetDomainName'))
  $member=New-IdentityReference -Sid (Get-EventValue $data @('MemberSid')) -Name (Get-EventValue $data @('MemberName')) -Domain (Get-EventValue $data @('MemberDomainName'))
  $activity=switch([int]$event.Id){
   4624 {[ordered]@{category='authentication';action='logon_success'}}
   4625 {[ordered]@{category='authentication';action='logon_failure'}}
   4648 {[ordered]@{category='authentication';action='explicit_credentials'}}
   4672 {[ordered]@{category='privilege';action='special_privileges_assigned'}}
   4720 {[ordered]@{category='account';action='account_created'}}
   4728 {[ordered]@{category='group';action='member_added_global'}}
   4729 {[ordered]@{category='group';action='member_removed_global'}}
   4732 {[ordered]@{category='group';action='member_added_local'}}
   4733 {[ordered]@{category='group';action='member_removed_local'}}
   4738 {[ordered]@{category='account';action='account_changed'}}
   4768 {[ordered]@{category='kerberos';action='ticket_granting_ticket_requested'}}
   4769 {[ordered]@{category='kerberos';action='service_ticket_requested'}}
   default {[ordered]@{category='windows_security_event';action=('event_id_'+[string]$event.Id)}}
  }
  $record=[ordered]@{
   event_record_id="$($event.MachineName):$($event.LogName):$($event.RecordId)"
   event_source="windows_event_log"
   timestamp_utc=$event.TimeCreated.ToUniversalTime().ToString("o")
   computer_name=[string]$event.MachineName
   event_id=[int]$event.Id
   subject=$subject
   target=$target
   related_identities=@($member | Where-Object {$null -ne $_})
   activity=$activity
   level=[string]$event.LevelDisplayName
   channel=[string]$event.LogName
   provider=[string]$event.ProviderName
   source_record=[ordered]@{channel=[string]$event.LogName;record_id=[string]$event.RecordId;provider=[string]$event.ProviderName}
   record_id=[long]$event.RecordId
   event_data=$data
   collection=[ordered]@{collector="Collect-SecurityEvents.ps1";collected_at_utc=[datetime]::UtcNow.ToString("o");query_start_utc=$Since.ToUniversalTime().ToString("o");requested_event_ids=$EventId}
  }
  $writer.WriteLine(($record|ConvertTo-Json -Depth 8 -Compress))
 }
} finally {$writer.Dispose()}
Write-Host "Exported $($events.Count) event(s) to $fullPath"
if($events.Count -eq 0){Write-Warning "No matching events were returned for the selected time range and event IDs. This does not prove the activity did not occur."}
Write-Warning "Exports may contain sensitive identity and host metadata. Store securely; never commit raw evidence to GitHub."
