# IdentityStrike — Virtual Lab Architecture

**Document status:** Proposed architecture
**Version:** 0.2
**Purpose:** Define the virtual environment required to conduct controlled Active Directory security experiments.

## 1. Architecture Objective

The IdentityStrike laboratory will provide a controlled environment for generating, collecting, and analysing Windows and Active Directory security events.

The environment must support the five proposed experimental scenarios and provide access to both endpoint and domain-controller telemetry.

The architecture is designed to support fair comparisons between three investigation conditions:

- **Condition A — Event-based:** Individual security events are examined without cross-event correlation or identity graph context.
- **Condition B — Correlation-based:** Security events are correlated using documented attributes such as timestamps, accounts, hosts, and available identifiers.
- **Condition C — Identity-enriched:** Correlated evidence is supplemented with relevant Active Directory identity relationships and calculated attack-path context.

The same underlying experimental activity and evidence should be used across the three conditions wherever possible.

## 2. Virtual Machines

### VM-01 — Windows Server

**Role:** Active Directory domain controller.

Planned responsibilities:

- Host Active Directory Domain Services (AD DS).
- Manage laboratory user and computer accounts.
- Provide domain authentication.
- Maintain test security groups and directory relationships.
- Generate relevant domain-controller security events.
- Provide directory information for identity-context enrichment.
- Provide DNS services for the laboratory domain, where configured as the domain's DNS server.

The server will contain only laboratory identities and configurations.

### VM-02 — Windows 11 Workstation

**Role:** Domain-joined endpoint.

Planned responsibilities:

- Join the laboratory Active Directory domain.
- Perform controlled authentication activities.
- Generate endpoint security events.
- Provide a realistic workstation environment for test-user activity.
- Generate supporting endpoint telemetry where required by an experiment.

The workstation will use laboratory accounts and will not contain real user or client information.

### VM-03 — Kali Linux

**Role:** Analysis and development environment.

Planned responsibilities:

- Support security analysis.
- Assist with authorised, controlled testing when required.
- Support event-processing and investigation workflows.
- Provide a Linux environment for later IdentityStrike development.
- Support the analysis of collected and normalised evidence.

The existing Kali VM will be reused rather than recreated.

Kali will not be treated as the authoritative source of Active Directory ground truth. Directory information and experimental ground truth must be independently documented and traceable to their original sources.

## 3. Virtual Network Architecture

**Proposed network name:** IdentityStrike-Lab

**Initial network option:** VirtualBox Host-only Adapter.

The laboratory network must:

- Permit communication between authorised laboratory VMs.
- Avoid bridged networking.
- Use a documented IP addressing plan.
- Avoid overlapping with existing host or virtual networks.
- Prevent unintended routing between the laboratory and external networks.

### 3.1 Network isolation considerations

A VirtualBox Host-only network allows communication between connected virtual machines and the host operating system. It does not provide complete isolation from the host.

The network configuration must therefore be reviewed before experiments begin.

An alternative is a VirtualBox Internal Network, which allows communication between connected VMs without directly connecting the host to that network. This option may provide stronger isolation but requires a separate management and evidence-transfer arrangement.

The final choice will be documented after evaluating the practical requirements of the laboratory.

### 3.2 Internet access

Internet access may be required temporarily for operating-system updates and software installation.

Where required:

- Updates should be performed outside experimental sessions.
- Any temporary internet-facing network adapter should be disabled before controlled experiments.
- Bridged networking must not be used.
- The active network configuration should be recorded before each experiment.

### 3.3 Addressing and DNS

A documented addressing plan will be established before domain configuration.

The final plan will record:

- Domain controller IP address.
- Workstation IP address.
- Kali IP address.
- Subnet and network configuration.
- DNS server address.
- Laboratory domain name.

The domain controller will provide the DNS service required for domain discovery and authentication, unless a different arrangement is explicitly documented.

No IP addresses or domain names are treated as final until the network is configured and verified.

## 4. Proposed Resource Allocation

| VM | RAM | CPU | Proposed disk |
|---|---:|---:|---:|
| Windows Server | 4–6 GB | 2 cores | 60–80 GB |
| Windows 11 workstation | 4–6 GB | 2 cores | 64–80 GB |
| Kali Linux | 6–8 GB when running alongside Windows VMs | 2–4 cores | Existing disk |

These are preliminary allocations, not mandatory minimums. Final settings will depend on installation requirements, available host resources, and actual performance.

The host machine has 32 GB of RAM. Resource allocation must leave sufficient memory for Windows 11 and VirtualBox itself.

Dynamically allocated virtual disks are preferred to avoid immediately reserving the full configured capacity.

Before creating the Windows VMs, available host storage will be checked against the combined expected disk requirements and additional space for snapshots, updates, and experimental evidence.

## 5. System Roles and Responsibilities

The Windows Server will provide the authoritative Active Directory domain environment.

The Windows 11 workstation will act as a domain member and generate controlled user and endpoint activity.

Kali will support analysis and development.

The responsibilities are deliberately separated:

- **Windows Server:** Directory services, identity relationships, domain authentication, and domain-controller telemetry.
- **Windows 11:** Domain-member activity and endpoint telemetry.
- **Kali:** Analysis, processing, correlation, enrichment, and development.

The distinction between original evidence, derived information, and independently documented experimental ground truth must be preserved throughout the research.

## 6. Security Boundaries

The laboratory must remain separate from production and third-party systems.

The following restrictions apply:

- No bridged network adapters for experimental VMs.
- No real user credentials.
- No production Active Directory accounts.
- No testing against external systems.
- No uncontrolled attack simulations.
- No transfer of sensitive client data into the research laboratory.
- No use of real personal information in test accounts.
- No exposure of laboratory services to public networks.

Before experiments begin, the network configuration must be verified and the authorised communication paths documented.

## 7. Time Synchronisation and Experimental Consistency

Accurate timestamps are important because event correlation depends partly on temporal relationships.

The laboratory must use a consistent time reference.

Before each experiment:

- Record the date, time, and timezone used by each system.
- Verify that the domain controller and workstation clocks are sufficiently aligned.
- Document any relevant VirtualBox time-synchronisation settings.
- Preserve original event timestamps during collection.
- Record any timestamp conversion performed during normalisation.

Time differences must be considered when evaluating event correlation. A temporal match alone must not be treated as proof of causation.

## 8. Evidence Collection Plan

The laboratory will eventually collect the following categories of evidence.

### 8.1 Domain controller

- Active Directory account and group information.
- Authentication-related Windows Security events.
- Account-management events.
- Group-management events.
- Relevant Kerberos authentication events.
- Directory snapshots or exports required for identity-context enrichment.

### 8.2 Windows workstation

- Logon and authentication events.
- Relevant endpoint activity.
- Supporting system telemetry where required.
- Evidence associated with controlled experimental actions.

### 8.3 Kali analysis environment

- Original collected evidence.
- Normalised event records.
- Correlation outputs.
- Identity-context enrichment outputs.
- Investigation findings and limitations.
- Experiment metadata and processing records.

### 8.4 Evidence integrity

Original evidence must be preserved separately from processed outputs.

Where practical, cryptographic hashes will be recorded to help verify evidence integrity.

Collection timestamps, source systems, relevant configuration details, and known telemetry gaps must also be documented.

Raw evidence containing sensitive information must not be published in the public GitHub repository.

## 9. Snapshots and Recovery

Virtual machine snapshots will be used where appropriate to preserve known laboratory states.

Potential snapshot points include:

- Clean operating-system installation.
- Configured domain controller.
- Domain-joined workstation.
- Pre-experiment baseline.

Snapshots must not replace independent evidence collection or experiment documentation.

The starting state and any restoration performed between experiments must be recorded to support reproducibility.

## 10. Implementation Sequence

The planned implementation order is:

1. Verify host storage and virtualisation resources.
2. Select the appropriate Windows Server evaluation version.
3. Finalise the laboratory network type and addressing plan.
4. Create and configure the isolated virtual network.
5. Install and configure the domain controller.
6. Configure laboratory DNS and verify domain services.
7. Install and domain-join the Windows workstation.
8. Configure and verify Windows auditing.
9. Verify time synchronisation and evidence collection.
10. Establish clean baseline snapshots.
11. Test the evidence collection process.
12. Begin controlled experiments.

Each stage must be validated before proceeding to the next.

## 11. Current Status

This document describes the proposed laboratory design.

The Windows 11 Enterprise evaluation guest has been installed. The Windows Server 2022 domain-controller VM is not yet operational; its installation was deferred after the virtual disk partition issue. The domain has not been promoted or validated.

The network configuration, addressing plan, domain configuration, and final resource allocations remain pending implementation. See [lab deployment and audit baseline](../docs/lab-deployment-and-audit-baseline.md) for the implementation runbook.

The final configuration will be recorded after implementation and validation.
