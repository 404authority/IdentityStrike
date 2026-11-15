# IdentityStrike â€” Windows Security Event Catalogue

**Document status:** Initial research specification
**Version:** 0.2
**Purpose:** Identify and justify the Windows Security events required for IdentityStrike's controlled experiments.

## 1. Purpose

This catalogue identifies candidate Windows Security Event IDs relevant to authentication, account management, privilege assignment, and Active Directory activity.

It will guide event collection, validation, and mapping to the IdentityStrike normalised event schema.

The selected events are not intended to provide complete coverage of Active Directory attacks. They represent an initial set of observable activities relevant to the research question.

Event availability, field completeness, and investigative value must be validated using actual laboratory evidence.

## 2. Authentication Events

### 2.1 Event ID 4624 â€” An account was successfully logged on

**Category:** Authentication
**Typical source:** Domain controller or workstation, depending on the logon activity.

**Purpose:** Records a successful logon.

**Potential investigative value:**

- Establishes that a successful logon was recorded.
- Provides information about the logon type.
- May identify the account and source network address.
- Can support authentication-sequence analysis across systems.
- Provides logon identifiers that may help associate related events on the same computer.

**Important fields to examine:**

- TargetUserName
- TargetDomainName
- TargetUserSid
- LogonType
- TargetLogonId
- IpAddress
- WorkstationName
- AuthenticationPackageName

**Limitations:**

- A successful logon does not establish malicious activity.
- Some fields may be unavailable depending on logon type and circumstances.
- The source IP may be absent or may not uniquely identify the originating device.
- Logon IDs are local to a computer and must not be treated as globally unique identifiers.

### 2.2 Event ID 4625 â€” An account failed to log on

**Category:** Authentication
**Typical source:** Domain controller or workstation, depending on where the failed logon is recorded.

**Purpose:** Records an unsuccessful logon attempt.

**Potential investigative value:**

- Helps identify failed authentication activity.
- Provides failure status and substatus information.
- Can support investigation of repeated authentication failures.
- May provide source and target account context.

**Important fields to examine:**

- TargetUserName
- TargetDomainName
- TargetUserSid, where available
- LogonType
- Status
- SubStatus
- IpAddress
- WorkstationName
- AuthenticationPackageName

**Limitations:**

- Failed logons can result from ordinary user mistakes, expired credentials, or service misconfiguration.
- A failed attempt does not establish that an account was compromised.
- Some fields may be unavailable or populated differently depending on the authentication scenario.

### 2.3 Event ID 4648 â€” A logon was attempted using explicit credentials

**Category:** Authentication
**Typical source:** Workstation or other system where the explicit-credential operation is recorded.

**Purpose:** Records an attempt to log on using explicitly supplied credentials.

**Potential investigative value:**

- Provides additional context about credential use.
- May help associate an initiating process or account with another authentication action.
- Can support investigation of activity involving alternate credentials.

**Important fields to examine:**

- SubjectUserName
- SubjectDomainName
- SubjectLogonId
- TargetUserName
- TargetDomainName
- TargetServerName
- ProcessName
- IpAddress

**Limitations:**

- Explicit credential use can be legitimate.
- The event does not establish that credentials were stolen or misused.
- It does not independently prove that the attempted logon succeeded.
- Related activity must be corroborated with other evidence.

## 3. Privilege and Account-Management Events

### 3.1 Event ID 4672 â€” Special privileges assigned to a new logon

**Category:** Privilege assignment
**Typical source:** System on which the privileged logon is recorded.

**Purpose:** Records assignment of sensitive privileges to a new logon session.

**Potential investigative value:**

- Helps identify logon sessions associated with sensitive privileges.
- Can provide context when investigating privileged authentication activity.
- May be correlated with other events using logon identifiers.

**Important fields to examine:**

- SubjectUserName
- SubjectDomainName
- SubjectLogonId
- PrivilegeList

**Limitations:**

- This event is not proof of privilege escalation.
- Legitimate administrative accounts may routinely generate it.
- It records privileges associated with a logon, not necessarily a change to group membership.
- Logon identifiers must be interpreted within their originating computer.

### 3.2 Event ID 4720 â€” A user account was created

**Category:** Account management
**Typical source:** Domain controller for domain-account creation; local system for local-account creation.

**Purpose:** Records creation of a user account.

**Potential investigative value:**

- Helps establish when account creation was recorded.
- Identifies the account performing the action and the newly created account.
- Supports investigation of unexpected account creation.
- Can be compared with directory snapshots.

**Important fields to examine:**

- SubjectUserName
- SubjectDomainName
- SubjectUserSid
- TargetUserName
- TargetDomainName
- TargetSid

**Limitations:**

- Account creation is not inherently malicious.
- The event does not establish the purpose or later use of the account.
- The source computer and account scope must be recorded to distinguish domain and local account activity.

### 3.3 Event ID 4728 â€” A member was added to a security-enabled global group

**Category:** Group membership change
**Typical source:** Domain controller for domain security groups.

**Purpose:** Records the addition of a member to a security-enabled global group.

**Potential investigative value:**

- Helps identify global group membership changes.
- Can provide evidence of changes involving privileged groups.
- Supports comparison between directory snapshots and recorded activity.
- Helps identify the initiating account and affected group/member.

**Important fields to examine:**

- SubjectUserName
- SubjectDomainName
- SubjectUserSid
- MemberName
- MemberSid
- TargetUserName
- TargetDomainName

**Limitations:**

- The significance depends on the group involved.
- Not every global group is privileged.
- Group membership changes do not independently prove malicious privilege escalation.
- The affected group's identity and security role must be established independently.

### 3.4 Event ID 4729 â€” A member was removed from a security-enabled global group

**Category:** Group membership change
**Typical source:** Domain controller for domain security groups.

**Purpose:** Records the removal of a member from a security-enabled global group.

**Potential investigative value:**

- Establishes recorded removals from global security groups.
- Supports analysis of changes in identity relationships.
- Can help establish the sequence of group membership modifications.

**Important fields to examine:**

- SubjectUserName
- SubjectDomainName
- SubjectUserSid
- MemberName
- MemberSid
- TargetUserName
- TargetDomainName

**Limitations:**

- A removal is not inherently malicious.
- The event does not establish the reason for the change.
- It must be interpreted alongside the relevant group, account, and directory state.

### 3.5 Event ID 4732 â€” A member was added to a security-enabled local group

**Category:** Group membership change
**Typical source:** Computer on which the local group exists.

**Purpose:** Records the addition of a member to a security-enabled local group.

**Potential investigative value:**

- Helps identify changes to local group membership.
- Can support investigations involving local administrative access.
- Provides additional context about changes to security-enabled local groups.
- May help distinguish local endpoint privilege changes from domain group changes.

**Important fields to examine:**

- SubjectUserName
- SubjectDomainName
- SubjectUserSid
- MemberName
- MemberSid
- TargetUserName
- TargetDomainName

**Limitations:**

- A local group change is not automatically a domain-level privilege change.
- The meaning depends on the host and group involved.
- It should be interpreted alongside the relevant host and directory context.
- The identity of a local group and its membership scope must be established before drawing conclusions.

### 3.6 Event ID 4733 â€” A member was removed from a security-enabled local group

**Category:** Group membership change
**Typical source:** Computer on which the local group exists.

**Purpose:** Records the removal of a member from a security-enabled local group.

**Potential investigative value:**

- Helps identify local group membership removals.
- Supports analysis of changes in local access relationships.
- Can be compared with other group-management events and directory or local-account snapshots.

**Important fields to examine:**

- SubjectUserName
- SubjectDomainName
- SubjectUserSid
- MemberName
- MemberSid
- TargetUserName
- TargetDomainName

**Limitations:**

- A removal is not inherently malicious.
- It does not establish why the change occurred.
- The affected computer and group scope must be documented.

### 3.7 Event ID 4738 â€” A user account was changed

**Category:** Account management
**Typical source:** Domain controller for domain-account changes; local system for local-account changes.

**Purpose:** Records a change to a user account.

**Potential investigative value:**

- Helps identify account modifications.
- Can provide context about changes to account attributes.
- Supports investigation of unexpected account configuration changes.

**Important fields to examine:**

- SubjectUserName
- SubjectDomainName
- SubjectUserSid
- TargetUserName
- TargetDomainName
- TargetSid
- Changed account attributes, where present

**Limitations:**

- The event does not establish why an account was modified.
- The exact information available depends on the changed attributes and event version.
- It should be compared with available account-state evidence.

## 4. Kerberos Authentication Events

### 4.1 Event ID 4768 â€” A Kerberos authentication ticket (TGT) was requested

**Category:** Kerberos authentication
**Typical source:** Domain controller.

**Purpose:** Records a Kerberos Ticket Granting Ticket request.

**Potential investigative value:**

- Helps establish Kerberos authentication activity.
- Provides account and client-address context.
- May support investigation of authentication failures and unusual ticket requests.
- Can contribute to authentication-sequence analysis.

**Important fields to examine:**

- TargetUserName
- TargetDomainName
- ServiceName
- IpAddress
- Status
- TicketOptions
- PreAuthType

**Limitations:**

- Ticket requests are normal domain activity.
- An unusual request requires additional context before interpretation.
- Event availability and field details depend on domain-controller auditing and event version.
- A ticket request does not by itself establish successful access to a service.

### 4.2 Event ID 4769 â€” A Kerberos service ticket was requested

**Category:** Kerberos authentication
**Typical source:** Domain controller.

**Purpose:** Records a Kerberos service-ticket request.

**Potential investigative value:**

- Provides context about requests for access to domain services.
- Can support analysis of authentication sequences.
- May help identify unusual service-ticket activity when compared with normal behaviour.
- Provides account, service, and client-address information where available.

**Important fields to examine:**

- TargetUserName
- TargetDomainName
- ServiceName
- ServiceSid, where available
- IpAddress
- Status
- TicketOptions
- TicketEncryptionType

**Limitations:**

- Service-ticket requests are normal domain activity.
- A ticket request does not establish that the requested service was successfully accessed.
- Interpretation requires account, host, service, and environment context.
- Field availability and naming may differ between event versions and operating-system releases.

## 5. Initial Event Selection

| Event ID | Activity | Initial priority |
|---|---|---|
| 4624 | Successful logon | Core |
| 4625 | Failed logon | Core |
| 4648 | Explicit credential use | Supporting |
| 4672 | Special privilege assignment | Core |
| 4720 | User account creation | Supporting |
| 4728 | Global group member added | Core |
| 4729 | Global group member removed | Supporting |
| 4732 | Local group member added | Supporting |
| 4733 | Local group member removed | Supporting |
| 4738 | User account modification | Supporting |
| 4768 | Kerberos TGT request | Core |
| 4769 | Kerberos service-ticket request | Core |

Priority is provisional. It will be revised after the laboratory environment and experiment scenarios are implemented and validated.

Additional events may be introduced if a scenario requires them. Event selection should be driven by research requirements rather than by the number of event types collected.

## 6. Collection Prerequisites

Before collecting these events, the laboratory must be configured to generate the relevant audit records.

The following Windows Advanced Audit Policy areas require consideration:

- Audit Logon
- Audit Credential Validation
- Audit Special Logon
- Audit User Account Management
- Audit Security Group Management
- Audit Kerberos Authentication Service
- Audit Kerberos Service Ticket Operations

The exact audit subcategories and success/failure settings must be verified on the relevant Windows systems.

Domain-controller events and workstation events must be distinguished. Not every event in this catalogue is generated on every host.

Audit policy configuration and effective policy should be recorded as part of the experimental environment documentation.

## 7. Event-Field Validation

The field lists above are candidate fields, not guaranteed fields.

Before implementing the normalisation pipeline:

1. Generate the relevant activity in the laboratory.
2. Collect the resulting event from the appropriate system.
3. Inspect its original event XML.
4. Record the provider, channel, computer name, event ID, event version, and available fields.
5. Map observed fields to the IdentityStrike normalised schema.
6. Record missing fields and differences between event versions.
7. Preserve the original event as evidence.

Where possible, event records should retain both the original XML and the parsed representation.

No field should be treated as universally available until validated against actual collected evidence.

## 8. Relationship to the Experimental Conditions

The event catalogue supports the three research conditions:

**Condition A â€” Event-based**

Uses individual collected events without cross-event correlation or identity graph context.

**Condition B â€” Correlation-based**

Uses documented relationships between events, such as account identifiers, hostnames, logon identifiers, timestamps, and other available attributes.

**Condition C â€” Identity-enriched**

Uses the correlated evidence from Condition B and supplements it with relevant Active Directory identity relationships and calculated attack-path context.

The event catalogue alone does not provide the identity relationships required by Condition C. Those relationships must be collected separately and linked through the IdentityStrike identity and relationship data model.

The same underlying evidence should be used across conditions wherever possible to avoid unfair comparisons.

## 9. Research Limitations

This catalogue has several limitations:

- It does not cover every Windows authentication mechanism.
- It does not provide complete visibility into endpoint or network activity.
- It does not independently identify malicious behaviour.
- It does not establish causation between separate events.
- It depends on appropriate audit configuration and successful evidence collection.
- It must be supplemented with independently collected Active Directory identity information for Condition C.
- Event absence must not automatically be interpreted as proof that an activity did not occur.

Additional telemetry, such as Sysmon, may be considered later if the research scenarios require it. Such additions must be documented separately and applied consistently across experimental conditions.

## 10. Current Status

**Status:** Candidate event catalogue.

The listed events are proposed collection targets. Actual event availability, XML fields, audit prerequisites, and source-system locations remain to be validated in the laboratory.

The catalogue will be updated after initial event-generation and collection tests.
