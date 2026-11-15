# Critical Analysis of Existing Research

**Project:** IdentityStrike
**Researcher:** 404authority
**Version:** 0.2
**Status:** Preliminary Critical Analysis

## 1. Purpose

This document critically examines two existing research frameworks relevant to IdentityStrike:

1. **HADES** â€” Active Directory attack detection and investigation.
2. **VACIR** â€” Active Directory attack-path remediation.

The purpose is to understand their research contributions, identify areas of overlap with IdentityStrike, establish appropriate research boundaries, and avoid presenting existing capabilities as original contributions.

The analysis also considers how these studies inform the proposed investigation of Active Directory identity context in security-event analysis.

## 2. HADES

**Full title:** HADES: Detecting and Investigating Active Directory Attacks via Whole Network Provenance Analytics.

**Authors:** Qi Liu, Kaibin Bao, Wajih Ul Hassan and Veit Hagenmeyer.

**Publication:** IEEE Transactions on Dependable and Secure Computing, 2026.

**DOI:** https://doi.org/10.1109/TDSC.2025.3611866

### 2.1 Research Problem

Conventional intrusion detection systems can struggle to identify sophisticated Active Directory attacks involving credential theft, lateral movement, and privilege escalation across multiple machines.

Analysing isolated events may not reveal the complete sequence of activities associated with an attack.

This creates a need for approaches capable of examining relationships between authentication events, logon sessions, and system activities across an environment.

### 2.2 Proposed Approach

HADES uses a two-stage architecture:

- Authentication anomaly detection.
- Logon session-based provenance tracing and attack graph construction.

It uses authentication logs, logon events, and system activity to reconstruct relationships between events across machines.

### 2.3 Main Contribution

An important contribution is its logon session-based execution partitioning and tracing approach.

This uses Windows logon session information to establish relationships between activities and reduce false dependencies when reconstructing attacks.

The research demonstrates the importance of establishing meaningful relationships between security events rather than relying exclusively on isolated event analysis.

### 2.4 Relevance to IdentityStrike

HADES is particularly relevant because both projects examine the importance of relationships when investigating Active Directory security activity.

It establishes an important boundary: IdentityStrike cannot claim originality simply because it correlates Windows event logs, reconstructs activity relationships, or uses attack graphs to investigate suspicious behaviour.

However, the proposed IdentityStrike experiment addresses a more specific comparison.

It will investigate whether pre-existing Active Directory identity relationship information provides additional investigative value when added to security-event evidence that has already undergone conventional correlation.

The distinction is between reconstructing relationships among observed activities and enriching correlated activity evidence with directory-derived identity context.

These approaches are related, but they are not automatically equivalent.

### 2.5 Implementation Considerations

Reproducing HADES completely would be beyond the initial scope of IdentityStrike.

Its cross-machine provenance tracing requires careful handling of Windows logon sessions, authentication events, system events, and relationships between activities.

IdentityStrike should not claim to implement HADES, reproduce its architecture, or achieve comparable performance without independently implementing and evaluating those capabilities.

## 3. VACIR

**Full title:** Detecting and preventing lateral movement and privilege escalation attacks within Microsoft Active Directory.

**Authors:** Tegha Hamza Akwo, Dekai Zhang, Lu Yu and Bing Zhang.

**Publication:** Computers & Security, published online 29 October 2026.

**Framework:** Vulnerability Aware Contextual Intervention and Remediation (VACIR).

**DOI:** https://doi.org/10.1016/j.cose.2026.105206

### 3.1 Research Problem

Existing Active Directory tools can identify potential attack paths, but determining which configuration changes should be implemented without disrupting legitimate operations remains difficult.

Remediation decisions must account for both security exposure and operational constraints.

### 3.2 Proposed Approach

Based on the available publication information, VACIR combines:

- Active Directory relationship data.
- Vulnerability intelligence.
- Weighted directed attack graphs.
- Integer Linear Programming.
- Satisfiability Modulo Theories.
- Operational constraints for remediation planning.

### 3.3 Main Contribution

VACIR develops an optimisation-based approach to selecting cost-effective and operationally constrained remediation actions.

Its contribution is relevant to the problem of reducing Active Directory attack-path exposure while considering the potential operational consequences of defensive changes.

### 3.4 Relevance to IdentityStrike

VACIR overlaps with several capabilities initially considered for IdentityStrike, particularly attack-path analysis, remediation prioritisation, and optimisation.

This reinforces the decision to move away from presenting PathRisk-style attack-path remediation as the primary research contribution.

IdentityStrike will instead focus on the investigative value of identity-context enrichment.

VACIR remains relevant as evidence that graph-based identity analysis and remediation are established research directions.

### 3.5 Implementation Considerations

Reproducing VACIR would require a reliable representation of Active Directory configuration states, a formal optimisation model, and an evaluation environment.

A complete reproduction is not necessary for IdentityStrike's initial research scope.

**Important limitation:** The current analysis is based on available publication information and abstract-level material. A complete assessment of VACIR's methodology, experiments, assumptions, and limitations requires examination of the full paper.

## 4. Comparative Analysis

| Research dimension | HADES | VACIR |
|---|---|---|
| Primary objective | Attack detection and investigation | Attack-path remediation |
| Main data | Authentication, logon, and system events | AD relationships and vulnerability intelligence |
| Main approach | Provenance tracing and attack graph construction | Graph optimisation |
| Main output | Reconstructed attack relationships and detection findings | Remediation plans |
| Principal relevance | Security-event investigation | Identity exposure reduction |
| Relationship to IdentityStrike | Informs the event investigation and correlation boundaries | Establishes boundaries for attack-path analysis and remediation |

The two studies address different aspects of Active Directory security.

HADES focuses on understanding relationships between observed activities to support attack detection and investigation.

VACIR focuses on selecting remediation actions to reduce attack-path exposure.

IdentityStrike draws on both areas but proposes a narrower experimental investigation: measuring whether Active Directory identity relationship information improves the investigation of already-correlated security-event evidence.

## 5. Preliminary Research Implications

The analysis establishes several important research boundaries:

1. Active Directory graph modelling and attack-path discovery are established research areas.
2. Attack detection using correlated authentication and system activity has been investigated.
3. Cross-machine attack reconstruction has advanced existing implementations.
4. Optimisation-based attack-path remediation has already been investigated.
5. Combining existing security tools does not independently establish research originality.
6. Identity relationship information and security-event correlation provide different forms of investigative context.
7. The additional value of incorporating identity relationships into correlated security-event investigations should be evaluated rather than assumed.

These implications help narrow the scope of IdentityStrike and prevent unnecessary duplication.

## 6. Proposed Direction for IdentityStrike

IdentityStrike will investigate whether enriching correlated security-event evidence with Active Directory identity context improves the identification and investigation of controlled identity-based attack sequences.

The proposed experiment will compare three investigation conditions:

**Condition A â€” Event-based investigation**

Individual security events are examined without cross-event correlation or identity graph context.

**Condition B â€” Correlation-based investigation**

Related security events are correlated using documented attributes such as timestamps, accounts, hosts, and available identifiers.

**Condition C â€” Identity-enriched investigation**

Correlated security-event evidence is enriched with relevant Active Directory identity relationships and calculated attack-path context.

### Proposed Evaluation Criteria

The comparison will consider:

- Identification of relevant controlled activities.
- True-positive and false-positive findings.
- False-negative findings.
- Precision and recall.
- F1-score, where appropriate.
- Investigation completeness.
- Correct identification of relevant identities and systems.
- Evidence traceability and quality.
- Investigation time.

The evaluation will use independently documented ground truth to determine whether investigation findings are supported by the actual controlled activities.

The research will not assume that Condition C is necessarily superior. Its additional context must provide measurable investigative value to justify its inclusion.

## 7. Research Boundaries and Limitations

This analysis is preliminary and has several limitations.

### 7.1 HADES

The HADES paper has been examined through its publicly accessible full text. Its findings inform the research boundaries described in this document.

However, this analysis does not constitute a complete independent reproduction or performance evaluation of HADES.

### 7.2 VACIR

The VACIR analysis is based on available publication information and abstract-level material.

Its full methodology, experimental results, assumptions, and limitations require further examination before a detailed critical assessment can be made.

### 7.3 Research Originality

The two studies do not establish that IdentityStrike's proposed research question is entirely unexplored.

A broader literature review is necessary to identify other research involving identity-context enrichment, event correlation, and security investigation.

No claim of research originality is made at this stage.

## 8. Conclusion

HADES and VACIR demonstrate that significant research has already been conducted in Active Directory attack detection, investigation, graph analysis, and remediation.

Their contributions establish important boundaries for IdentityStrike.

The project will not attempt to reproduce advanced provenance analytics or develop another general-purpose attack-path remediation framework.

Instead, it will investigate whether Active Directory identity relationships and calculated attack-path context provide additional value when enriching conventionally correlated security-event evidence.

The value of this approach will be determined through controlled experimentation, measurable evaluation criteria, and transparent documentation of limitations.

## 9. References

1. Liu, Q., Bao, K., Hassan, W. U., & Hagenmeyer, V. (2026). *HADES: Detecting and Investigating Active Directory Attacks via Whole Network Provenance Analytics.* IEEE Transactions on Dependable and Secure Computing.
   https://doi.org/10.1109/TDSC.2025.3611866

2. Akwo, T. H., Zhang, D., Yu, L., & Zhang, B. (2026). *Detecting and preventing lateral movement and privilege escalation attacks within Microsoft Active Directory.* Computers & Security.
   https://doi.org/10.1016/j.cose.2026.105206

---

**Review status:** Preliminary critical analysis. Further literature examination is required before finalising the research gap and research questions.
**Version:** 0.2
**Researcher:** 404authority
