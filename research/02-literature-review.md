# Literature Review

**Project:** IdentityStrike
**Researcher:** 404authority
**Version:** 0.2
**Status:** Preliminary literature review

## 1. Introduction

Microsoft Active Directory (AD) is widely used for enterprise identity and access management. Its relationships between users, computers, groups, permissions, and privileged accounts create opportunities for privilege escalation and lateral movement when improperly configured.

Research into Active Directory security has examined attack-path discovery, graph-based security modelling, privilege escalation, attack detection, and remediation. Separately, security monitoring research has investigated how event logs and other telemetry can be used to identify suspicious activities.

These areas are related, but they address different aspects of security investigation. Event correlation can connect activity across accounts, hosts, and time, while Active Directory relationship analysis can provide information about permissions and potential access paths.

This review examines selected research in these areas to establish the background for IdentityStrike and identify a research question that can be evaluated experimentally.

## 2. Active Directory Attack-Path Analysis

Guo et al. (2022) investigated algorithms for defending Active Directory-style attack graphs. Their research models relationships between accounts, computers, and security groups as directed graphs and examines how defenders can disrupt attacker paths.

Their work demonstrates that attack-path analysis and graph-based defence are established research areas.

**Relevance to IdentityStrike:** The project cannot claim novelty simply by representing Active Directory relationships as graphs, identifying paths to privileged accounts, or analysing ways to disrupt those paths. Instead, this research provides a foundation for examining whether identity relationship information adds value when investigating correlated security-event evidence.

## 3. Graph-Based Identity Security

Elmiger et al. (2023/2024) examined graph-based analysis of Microsoft cloud tenant relationships. Their research demonstrated how graph theory can reveal relationships between cloud entities and identify potential attack paths.

Other research has investigated graph metrics and analytical approaches for identifying important nodes and relationships in identity environments.

**Relevance to IdentityStrike:** Graph-based identity analysis and attack-path discovery already have substantial research foundations. IdentityStrike will therefore treat graph-derived identity information as an additional source of investigative context rather than presenting graph construction or path discovery as its principal research contribution.

## 4. Active Directory Attack Detection

Research into Active Directory detection has examined Windows Security Event Logs, authentication activity, privilege escalation, and lateral movement.

Tastemirov and Bekbolatov (2026) reviewed studies published between 2018 and 2025 on machine-learning approaches to Active Directory attack detection using Windows Security Event Logs. Their review identifies challenges involving labelled datasets, multi-stage attack detection, real-time deployment, and explainability.

The HADES research investigates Active Directory attacks using whole-network provenance analytics. Its approach highlights the importance of examining relationships between events across an environment rather than treating every event as an isolated record.

**Relevance to IdentityStrike:** Existing detection research demonstrates the importance of event relationships, telemetry, and multi-stage activity analysis. IdentityStrike will investigate a narrower question: whether adding Active Directory identity relationships and attack-path context to already-correlated event evidence improves the quality of security investigations.

The project does not aim to reproduce or claim equivalence with advanced provenance-based detection systems.

## 5. Attack-Path Remediation

Existing research has explored graph-based remediation and defensive optimisation.

Guo et al. (2022) studied how defenders can block selected edges in Active Directory attack graphs to make attacker paths more difficult.

Akwo et al. (2026), in their study of detecting and preventing lateral movement and privilege escalation within Microsoft Active Directory, further investigate approaches to identifying and addressing identity-related attack paths.

**Relevance to IdentityStrike:** Developing another basic attack-path remediation tool would risk duplicating established work. Remediation and attack-path analysis may provide useful background and supporting context, but they are not the primary research objective.

## 6. Preliminary Research Observations

The initial literature search suggests the following:

1. Active Directory attack-path modelling is an established research area.
2. Graph-based approaches have been applied to identity exposure analysis and remediation.
3. Security-event detection has been studied using traditional and advanced analytical approaches.
4. Multi-stage attack detection, dataset availability, and explainability remain important challenges.
5. Event correlation and identity relationship analysis provide different forms of security information.
6. The additional investigative value of enriching correlated security-event evidence with Active Directory identity context warrants further examination.

These observations are preliminary and require further verification through a broader literature search and examination of additional relevant publications.

## 7. Proposed Research Direction

IdentityStrike will investigate whether enriching correlated security-event evidence with Active Directory identity context improves the identification and investigation of controlled identity-based attack sequences.

The proposed experimental comparison will examine three conditions:

- **Condition A â€” Event-based:** Investigation using individual security events without cross-event correlation or identity graph context.
- **Condition B â€” Correlation-based:** Investigation using correlated security events based on documented attributes such as timestamps, accounts, hosts, and available identifiers.
- **Condition C â€” Identity-enriched:** Investigation using correlated security-event evidence enriched with relevant Active Directory identity relationships and calculated attack-path context.

The conditions will be evaluated against equivalent underlying experimental activity wherever possible.

Evaluation will consider:

- Identification of relevant controlled activities.
- False-positive and false-negative findings.
- Precision, recall, and F1-score where the evaluation unit supports their calculation.
- Investigation completeness.
- Correct identification of relevant identities, systems, and relationships.
- Traceability and quality of supporting evidence.
- Time required to reach an investigation finding.

The research will not assume that identity-context enrichment necessarily improves investigation outcomes. Its value will be determined through experimental comparison.

## 8. Preliminary Research Gap

The literature reviewed establishes that Active Directory attack-path analysis, graph-based identity security, and security-event detection are existing research areas.

However, the selected sources do not, by themselves, establish whether enriching conventionally correlated security-event evidence with Active Directory identity relationship context produces measurable improvements in investigation outcomes.

IdentityStrike will examine this question through a controlled comparison of event-based, correlation-based, and identity-enriched investigation approaches.

This is a preliminary research gap, not a claim that no previous research has addressed the subject. A broader literature search and more detailed examination of related work are required before making a defensible originality claim.

## 9. Limitations of This Review

This document is an initial literature review, not a completed systematic literature review.

The sources identified so far do not represent every relevant publication. Full-text examination, verification of publication details, and additional searches are required before finalising the research gap.

Some observations are based on the scope and findings described in the available publication information and must be checked against the full papers before being treated as detailed methodological conclusions.

No experimental results or claims of originality are made at this stage.

## 10. References

1. Guo, M., Li, J., Neumann, A., Neumann, F., & Nguyen, H. (2022). *Practical Fixed-Parameter Algorithms for Defending Active Directory Style Attack Graphs.* AAAI-22.
   https://ojs.aaai.org/index.php/AAAI/article/download/21167/20916

2. Elmiger, M., Lemoudden, M., Pitropakis, N., et al. (2023/2024). *Start thinking in graphs: using graphs to address critical attack paths in a Microsoft cloud tenant.* International Journal of Information Security.
   https://doi.org/10.1007/s10207-023-00751-6

3. Tastemirov, A., & Bekbolatov, M. (2026). *A Systematic Literature Review on Machine Learning Models for Active Directory Attack Detection Using Windows Security Event Logs.*
   https://doi.org/10.66571/tsarka-3134-6057-04

4. Akwo, T. H., Zhang, D., Yu, L., & Zhang, B. (2026). *Detecting and preventing lateral movement and privilege escalation attacks within Microsoft Active Directory.* Computers & Security.
   https://doi.org/10.1016/j.cose.2026.105206

5. *HADES: Detecting and Investigating Active Directory Attacks via Whole Network Provenance Analytics.* IEEE Transactions on Dependable and Secure Computing.
   https://doi.org/10.1109/TDSC.2025.3611866

---

**Review status:** Preliminary. The research gap and final research questions remain subject to further literature review and verification.
**Version:** 0.2
**Researcher:** 404authority
