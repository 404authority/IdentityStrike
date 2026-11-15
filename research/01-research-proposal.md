# IdentityStrike: Research Proposal

## Measuring the Value of Active Directory Identity Context in Security Alert Investigation

**Researcher:** 404authority
**Research Type:** Experimental Cybersecurity Research
**Research Domain:** Identity Security, Active Directory and Detection Engineering
**Version:** 0.2
**Status:** Proposed Research

---

## 1. Abstract

Microsoft Active Directory (AD) provides centralized identity and access management within many enterprise environments. Its relationships between users, computers, groups, permissions, and privileged accounts provide important context for understanding security-related activity.

Security monitoring systems collect events from endpoints and infrastructure to identify suspicious activities. However, individual events may provide limited investigative context. Conventional event correlation can connect related records using attributes such as timestamps, accounts, hosts, and other available identifiers, but may not fully represent the identity relationships and access paths associated with the activity.

This research proposes an experimental framework for investigating whether enriching correlated security-event evidence with Active Directory identity context improves the identification and investigation of controlled identity-based attack sequences.

An isolated Active Directory laboratory will be constructed to generate controlled identity-related activities and benign comparison activities. The collected evidence will be evaluated under three investigation conditions: individual event-based analysis, correlated event-based analysis, and correlated analysis enriched with Active Directory identity context.

BloodHound CE will support identity relationship discovery, while Windows Security auditing, Sysmon, and Wazuh will support telemetry collection and security monitoring. Python-based analytical components and data analysis libraries will support the processing and comparison of experimental evidence.

The research will evaluate identification performance, false-positive and false-negative findings, investigation completeness, evidence quality, and investigation time.

The objective is to determine whether identity-context enrichment provides measurable investigative value beyond conventional event correlation, while documenting its limitations and the conditions under which it may or may not improve investigation outcomes.

## 2. Background and Problem Statement

Enterprise identity infrastructure provides centralized authentication, authorization, and access management.

Microsoft Active Directory enables organizations to manage users, computers, security groups, and access permissions through a centralized directory service.

These relationships are relevant to security investigations because an account's permissions and group memberships can influence what resources it can access and what actions it can perform.

Security monitoring systems collect events associated with authentication, account management, privilege changes, process execution, and other system activities.

However, an individual security event may not provide enough information to establish the broader context of an activity.

For example, a successful authentication event may identify an account and a target computer, but may not independently explain the account's relationship to privileged groups or the resources it can potentially access.

Event correlation can provide additional context by connecting records associated with the same account, host, or activity across time.

Nevertheless, correlated events and identity relationship information represent different sources of investigative evidence.

This creates an important research question:

**Does adding Active Directory identity context to already-correlated security-event evidence improve the quality and accuracy of security investigations?**

The challenge is not simply identifying suspicious events or discovering potential attack paths independently. It is determining whether combining these forms of information provides meaningful additional investigative value.

IdentityStrike will investigate this question through controlled experimentation.

## 3. Research Aim

The primary aim of this research is to investigate whether enriching correlated security-event evidence with Active Directory identity context improves the identification and investigation of controlled identity-based attack sequences.

## 4. Research Objectives

The study will pursue the following objectives:

1. Design and implement an isolated Active Directory laboratory environment.
2. Develop controlled identity-related attack scenarios and benign comparison scenarios.
3. Collect and document relevant Windows security events, endpoint telemetry, and Active Directory identity relationship data.
4. Establish independently documented ground truth for each experimental scenario.
5. Implement three investigation conditions: individual event-based, correlated event-based, and identity-enriched investigation.
6. Evaluate and compare the investigative outcomes produced under the three conditions.
7. Analyse the results using defined evaluation criteria and document the limitations of identity-context enrichment.

## 5. Research Questions

**RQ1:** What investigative information can be obtained from individual security events when examining controlled identity-based attack activities?

**RQ2:** To what extent does conventional event correlation improve the identification and investigation of controlled identity-based attack sequences compared with individual event analysis?

**RQ3:** Does enriching correlated security-event evidence with Active Directory identity context improve investigative outcomes compared with conventional event correlation?

**RQ4:** What effect does identity-context enrichment have on investigation completeness, evidence quality, and investigation time?

**RQ5:** What limitations, false positives, and telemetry gaps affect the usefulness of Active Directory identity context during security investigations?

## 6. Research Hypotheses

The study will examine the following preliminary hypotheses.

**H1 â€” Event Correlation Hypothesis**

Correlating related security events using documented attributes will provide additional investigative information compared with analysing individual events independently.

**H2 â€” Identity Context Hypothesis**

Enriching correlated security-event evidence with relevant Active Directory identity relationships will improve at least some measurable aspects of investigation outcomes compared with conventional event correlation.

**H3 â€” Investigation Quality Hypothesis**

Identity-context enrichment may improve the completeness and traceability of investigation findings by providing additional information about identities, permissions, and potential access relationships.

These hypotheses will be evaluated using experimental evidence. Improvements will not be assumed in advance, and results may show that identity context provides limited, inconsistent, or no measurable benefit for particular scenarios.

## 7. Research Methodology

The study will employ a controlled experimental approach.

An isolated Active Directory environment will be used to generate repeatable identity-related activities and benign administrative activities.

The same underlying experimental activity and corresponding collected evidence will be evaluated under three investigation conditions.

### 7.1 Experimental Conditions

| Condition | Description |
|---|---|
| **A â€” Event-based** | Individual security events are examined without cross-event correlation or identity graph context. |
| **B â€” Correlation-based** | Related security events are correlated using documented attributes such as timestamps, accounts, hosts, and available identifiers. |
| **C â€” Identity-enriched** | Correlated security-event evidence is enriched with relevant Active Directory
