# Lab deployment and Windows audit baseline

## Purpose and safety

This runbook describes how to turn the proposed IdentityStrike virtual architecture into a small, isolated AD test domain. It is for a **fresh, dedicated Windows Server VM and a dedicated Windows 11 evaluation VM only**.

Do not run domain-promotion, audit-policy, account-creation, or domain-join commands on the Windows 11 host or on a production machine. Take VirtualBox snapshots before changing either guest. Use only synthetic accounts and passwords created for this lab.

## 1. VirtualBox network

Create a VirtualBox network named `IdentityStrike-Lab`.

Preferred isolation for experiment sessions:

- Attach the Windows Server and Windows 11 guest to the same **Internal Network** named `IdentityStrike-Lab`.
- Do not use Bridged networking.
- Do not attach a NAT adapter during controlled experiment runs.
- If temporary internet access is needed for updates, do it before experiments, then shut down the VM and remove/disable the NAT adapter before collecting evidence.
- Kali is optional for this initial Windows event study. If it is attached to the lab network, use a second adapter configured for the same Internal Network and document that change.

An Internal Network isolates the guest network from the host. If host-to-guest management is required, a Host-only network is an alternative, but the host then has network access to the lab. Document the chosen arrangement and do not assume Host-only is equivalent to an Internal Network.

## 2. Addressing plan

Use the following example only if it does not conflict with another virtual network:

| Machine | Hostname | IPv4 | DNS |
|---|---|---|---|
| Windows Server | `IdentityStrike-DC01` | `10.10.10.10/24` | `10.10.10.10` |
| Windows 11 | `IdentityStrike-WKS01` | `10.10.10.20/24` | `10.10.10.10` |

- Domain DNS name: `lab.example`
- NetBIOS name: `LAB`
- Subnet: `10.10.10.0/24`
- Default gateway: leave blank on this isolated Internal Network unless the lab later introduces a documented router.

On each VM, first inspect the actual adapter name:

```powershell
Get-NetAdapter
Get-NetIPConfiguration
```

Set the static IPv4 address and DNS using the adapter name shown on that VM. Example for the Server VM:

```powershell
New-NetIPAddress -InterfaceAlias "Ethernet" -IPAddress "10.10.10.10" -PrefixLength 24
Set-DnsClientServerAddress -InterfaceAlias "Ethernet" -ServerAddresses "10.10.10.10"
```

If a static address already exists, inspect it before making changes; do not blindly run `New-NetIPAddress` again. Configure the workstation with `10.10.10.20/24` and DNS `10.10.10.10`.

## 3. Prepare the Server VM

1. Install Windows Server 2022 Desktop Experience in the dedicated VM.
2. Rename it to `IdentityStrike-DC01` and restart.
3. Configure the static IP and DNS from the table above.
4. Verify the network adapter and address.
5. Take a VirtualBox snapshot named `Server-clean-before-AD`.

Set the hostname from an elevated PowerShell session if required:

```powershell
Rename-Computer -NewName "IdentityStrike-DC01" -Restart
```

After restart, install AD DS tools and promote this dedicated VM to a new forest:

```powershell
Install-WindowsFeature AD-Domain-Services -IncludeManagementTools
Install-ADDSForest -DomainName "lab.example" -DomainNetbiosName "LAB" -InstallDNS
```

The promotion wizard asks for a Directory Services Restore Mode (DSRM) password and confirmation. Use a unique lab-only password and store it securely. The VM will restart. This command creates a new AD forest; do not run it on an existing domain controller.

After restart, sign in with the domain Administrator account and verify:

```powershell
Get-ADDomain | Format-List DNSRoot,NetBIOSName,DomainSID
Get-ADForest | Format-List Name,RootDomain
dcdiag /q
```

Resolve any domain-controller or DNS errors before joining the workstation. Take a snapshot named `IdentityStrike-DC01-ADDS-configured`.

## 4. Create synthetic lab identities and a test group

Run on the domain controller in elevated PowerShell. This creates an OU, two ordinary test users, and a security group. It does not make either test user a Domain Admin.

```powershell
$base = (Get-ADDomain).DistinguishedName
New-ADOrganizationalUnit -Name "IdentityStrike" -Path $base
$ou = "OU=IdentityStrike,$base"
New-ADOrganizationalUnit -Name "Users" -Path $ou
New-ADOrganizationalUnit -Name "Groups" -Path $ou

New-ADGroup -Name "Lab-Research-Group" -SamAccountName "Lab-Research-Group" -GroupScope Global -GroupCategory Security -Path "OU=Groups,$ou"

$alicePassword = Read-Host "Enter a unique lab-only password for alice" -AsSecureString
New-ADUser -Name "Alice Synthetic" -SamAccountName "alice" -UserPrincipalName "alice@lab.example" -Path "OU=Users,$ou" -AccountPassword $alicePassword -Enabled $true

$bobPassword = Read-Host "Enter a unique lab-only password for bob" -AsSecureString
New-ADUser -Name "Bob Synthetic" -SamAccountName "bob" -UserPrincipalName "bob@lab.example" -Path "OU=Users,$ou" -AccountPassword $bobPassword -Enabled $true

Add-ADGroupMember -Identity "Lab-Research-Group" -Members "alice"
Get-ADUser alice -Properties SID,Enabled
Get-ADGroupMember Lab-Research-Group
```

These accounts and the group are synthetic research objects. The test group is not privileged merely because it exists or has a security-group type. If a later scenario examines privilege, document the actual permissions separately.

## 5. Join the Windows 11 guest

1. Rename the guest to `IdentityStrike-WKS01` and restart.
2. Configure its static IP as `10.10.10.20/24` and DNS as `10.10.10.10`.
3. Confirm it can resolve the domain controller using the domain DNS server.
4. Join the domain from an elevated PowerShell session:

```powershell
Add-Computer -DomainName "lab.example" -Credential (Get-Credential -UserName "LAB\Administrator" -Message "Enter the lab domain administrator password") -Restart
```

After restart, sign in using a synthetic domain account. Verify domain discovery:

```powershell
whoami /upn
nltest /dsgetdc:lab.example
Resolve-DnsName lab.example
```

Take a snapshot named `IdentityStrike-WKS01-domain-joined`.

## 6. Configure the required audit subcategories

Apply these settings only inside the dedicated lab VMs, using an elevated PowerShell or Command Prompt. The commands enable auditing; they do not generate the activity themselves.

### On both the domain controller and workstation

```powershell
auditpol /set /subcategory:"Logon" /success:enable /failure:enable
auditpol /set /subcategory:"Special Logon" /success:enable
```

### On the domain controller

```powershell
auditpol /set /subcategory:"Credential Validation" /success:enable /failure:enable
auditpol /set /subcategory:"Kerberos Authentication Service" /success:enable /failure:enable
auditpol /set /subcategory:"Kerberos Service Ticket Operations" /success:enable /failure:enable
auditpol /set /subcategory:"User Account Management" /success:enable /failure:enable
auditpol /set /subcategory:"Security Group Management" /success:enable /failure:enable
```

Verify the effective policy on each VM:

```powershell
auditpol /get /category:*
```

Domain Group Policy can override local settings. If the expected audit subcategories are not enabled, inspect the applied policy and resolve the conflict within the lab before collecting. Record the effective audit policy with the experiment metadata.

### Event families and expected source

| Event ID | Activity | Expected source |
|---:|---|---|
| 4624 / 4625 | Successful / failed logon | Workstation and/or DC, depending on logon |
| 4648 | Explicit credentials used | System where the explicit-credential activity occurs |
| 4672 | Special privileges assigned to a new logon | System recording that logon |
| 4720 / 4738 | User account created / changed | Domain controller |
| 4728 / 4729 | Member added to / removed from a global security group | Domain controller |
| 4732 / 4733 | Member added to / removed from a domain-local security group | Domain controller |
| 4768 / 4769 | Kerberos TGT / service ticket request | Domain controller acting as KDC |

Event presence depends on the actual action, audit policy, event version, and which system records it. The table is a collection plan, not a guarantee that every event will appear in every scenario.

## 7. Verify time and event collection

On both Windows guests:

```powershell
Get-Date
w32tm /query /status
```

Record the output and check that the clocks are sufficiently aligned for the planned correlation window. Do not infer causality from timestamps alone.

After performing a small, documented benign test action, inspect recent Security events:

```powershell
$ids = 4624,4625,4648,4672,4720,4728,4729,4732,4733,4738,4768,4769
Get-WinEvent -FilterHashtable @{LogName="Security"; Id=$ids; StartTime=(Get-Date).AddHours(-2)} -MaxEvents 100 |
    Select-Object TimeCreated,Id,MachineName,RecordId
```

If no records appear, verify the action, event source, time range, audit policy, and permissions. An empty query is not proof that the activity did not occur.

## 8. Run IdentityStrike collectors

Run the Windows event collector locally on each Windows machine for its own Security log. Use a destination outside the Git working tree:

```powershell
.\scripts\Collect-SecurityEvents.ps1 -Since (Get-Date).AddHours(-2) -OutputPath "E:\IdentityStrike-Evidence\IdentityStrike-DC01-events.jsonl"
```

Repeat on the workstation with a distinct output filename.

Run the AD snapshot collector on the domain controller or another authorised domain-joined host with the ActiveDirectory module:

```powershell
.\scripts\Export-ADSnapshot.ps1 -OutputDirectory "E:\IdentityStrike-Evidence\AD-snapshot-001"
```

The collectors are intended to be read-only. Review their output and warnings; validate the event JSONL with the Python CLI before using it in an experiment. The common event-field mappings are partial and must be checked against actual EventData. Preserve original exports unchanged.

## 9. Baseline and experiment readiness checklist

Before marking the lab READY in the experiment register, confirm:

- [ ] Server and workstation are dedicated VMs with current snapshots.
- [ ] Both VMs use the documented isolated network; no Bridged or active NAT adapter is present during experiments.
- [ ] AD DS, DNS, domain discovery, and workstation domain join are verified.
- [ ] Only synthetic accounts and test groups exist in the research OU.
- [ ] Required audit subcategories are enabled and their effective state is recorded.
- [ ] Clock status is recorded on both systems.
- [ ] A benign test action produces the expected source event(s).
- [ ] Both collectors run and their outputs pass initial structural validation.
- [ ] Evidence is stored outside Git in encrypted private storage.
- [ ] Initial AD state and ground truth are documented independently.
- [ ] The experiment register still marks scenarios PLANNED until an actual execution is documented.

## 10. Evidence and rollback

Keep raw event exports, directory snapshots, ground-truth records, and run manifests in private encrypted storage. Never commit them to GitHub. Record SHA-256 hashes and collection metadata. A hash supports integrity checking but does not prove source authenticity or completeness.

Restore VM snapshots only when the experiment protocol calls for it. Record which snapshot was restored and whether the restoration changed the starting state. Do not silently overwrite earlier experiment evidence.

## Current status

This is a deployment runbook, not evidence that the domain has been configured. The Windows Server domain controller must still be installed and validated before collector verification and A/B/C experiments can begin.
