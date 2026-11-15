# Research Direction and Preliminary Research Questions

**Project:** IdentityStrike
**Researcher:** 404authority
**Version:** 0.2
**Status:** Proposed research direction

## 1. Background

Security investigations involving Active Directory environments may require analysts to examine individual security events, correlate related activities and understand the identity relationships associated with the affected accounts and systems.

Existing research has investigated Active Directory attack-path analysis, system-level provenance, security-event correlation, alert investigation and remediation optimisation.

Research such as HADES, RAPID, AISS and VACIR demonstrates that these areas are already established. IdentityStrike therefore does not assume that event correlation, identity graphs or attack-path analysis are new contributions.

Instead, the research focuses on a narrower question: whether adding Active Directory identity context to already-correlated security-event evidence provides measurable additional value during the investigation of controlled identity-based attack sequences.

## 2. Research Problem

Security events can provide evidence of authentication activity, account changes, privilege-related activity and other security-relevant behaviour. However, individual events may not reveal how the involved accounts and systems relate to the wider Active Directory environment.

Event correlation can help establish relationships between multiple recorded activities. Nevertheless, correlated events may still provide limited information about the directory relationships associated with the identities involved.

For example, an event involving an ordinary user account may become more relevant to an investigation when the account's documented group memberships, permissions or relationships with other identities and systems are considered.

However, the presence of an identity relationship or calculated graph path does not, by itself, establish compromise, malicious intent, exploitability or a causal relationship between events.

The research will experimentally investigate whether enriching correlated security-event evidence with documented Active Directory identity relationships improves the identification and investigation of controlled identity-based attack sequences.

## 3. Research Aim

To design and experimentally evaluate a method for enriching correlated security-event evidence with Active Directory identity context, and to measure its additional investigative value compared with event-based and correlation-based approaches.

## 4. Research Questions

**Primary Research Question**

Does enriching correlated security-event evidence with Active Directory identity context improve the identification and investigation of controlled identity-based attack sequences?

**Supporting Research Questions**

**RQ1:** How can documented Active Directory identity relationships be incorporated into correlated security-event evidence in a traceable and explainable manner?

**RQ2:** To what extent does identity-context enrichment improve the identification of relevant identities, systems and relationships compared with event-based and correlation-based investigation?

**RQ3:** What effect does identity-context enrichment have on investigation completeness, false associations, evidence traceability and investigation time?

**RQ4:** Under what conditions does identity-context enrichment provide limited or no additional investigative value?

## 5. Experimental Conditions

The study will compare three investigation approaches using the same underlying controlled experimental activities and evidence wherever possible.

### Condition A: Event-based investigation

Individual security events are examined without cross-event correlation or identity-graph context.

### Condition B: Correlation-based investigation

Security events are correlated using documented attributes such as timestamps, account identifiers, host information and other available event identifiers.

### Condition C: Identity-enriched investigation

Correlated security-event evidence is enriched with relevant, documented Active Directory identity relationships and calculated attack-path context.

The purpose of these conditions is to distinguish the investigative value provided by individual events, event correlation and additional identity context.

The study will not assume that Condition C will necessarily outperform the other conditions. Its benefits and limitations will be determined through experimental evaluation.

## 6. Evaluation Metrics

The proposed evaluation will consider the following measures:

- **Identification accuracy:** Whether relevant controlled activities, identities and systems are correctly identified.
- **Precision and recall:** Where the experimental ground-truth labels and evaluation units support their calculation.
- **F1-score:** Where precision and recall are appropriate.
- **Investigation completeness:** Whether relevant evidence, identities and documented relationships are identified.
- **False association rate:** Whether unrelated events, identities or relationships are incorrectly connected.
- **Evidence traceability:** Whether investigative conclusions can be traced to their supporting event records and directory information.
- **Investigation time:** The time required to complete the defined investigation task under each condition.

True-positive, false-positive, false-negative and true-negative counts will be used where the evaluation design provides a clearly defined unit of classification.

Metrics and calculation methods will be specified before experimentation. Ground-truth labels will be established independently from the controlled laboratory activities rather than derived from IdentityStrike's own outputs.

## 7. Proposed Technical Framework

IdentityStrike will be developed as a research framework containing the following components:

**Identity data collection:** Obtain structured Active Directory identity and relationship information from the controlled laboratory environment.

**Event collection:** Collect relevant Windows Security events and other selected system telemetry.

**Event correlation:** Associate related security events using documented correlation rules and available event attributes.

**Identity-context enrichment:** Connect identities and systems appearing in correlated evidence to relevant Active Directory relationships.

**Investigation analysis:** Present relevant identities, systems, relationships and calculated graph paths while distinguishing recorded evidence from derived information.

**Investigation output:** Generate explainable reports that preserve evidence references, relationship details, correlation rationale and identified limitations.

## 8. PathRisk

PathRisk is proposed as the identity-context enrichment component within IdentityStrike.

Its intended responsibilities include:

1. Structured Active Directory identity-data ingestion.
2. Construction and analysis of an identity relationship graph.
3. Mapping of event-related identities and systems to directory objects.
4. Discovery of relevant identity relationships and calculated graph paths.
5. Identification of documented privilege and access relationships.
6. Explainable investigation output.
7. Traceability between derived relationships and their supporting source data.

PathRisk will support the experimental comparison by providing identity-context information for Condition C.

It is not intended to replace established platforms such as BloodHound or Wazuh. The research contribution will be assessed through the experimental method and evaluation, rather than the existence of another graph-analysis or event-monitoring tool.

## 9. Research Boundaries and Inference Limitations

The initial implementation will use an isolated Active Directory laboratory with synthetic accounts, controlled configurations and authorised attack simulations.

The initial evaluation will focus on technical performance and the quality of investigative information. It will not claim to demonstrate improvements in real-world human analyst decision-making.

The research will distinguish three information categories:

- **Observed evidence:** Information directly recorded through laboratory activity and collected telemetry.
- **Derived information:** Information calculated through event correlation, identity mapping or graph analysis.
- **Unknown information:** Facts that cannot be established from the available evidence.

An alert, event or calculated graph path will not independently be treated as proof of account compromise, malicious intent, privilege escalation, exploitability or causation.

The research will also document telemetry limitations, missing information, alternative explanations and the boundaries of the experimental environment.

## 10. Preliminary Contribution

The intended contribution is an experimentally evaluated method for incorporating Active Directory identity context into correlated security-event investigations.

The research will compare three investigation conditions to determine whether identity-context enrichment provides measurable additional investigative information, which aspects of investigation benefit, and what limitations or costs are introduced.

The study will aim to provide reproducible experimental evidence rather than assume that identity enrichment is inherently beneficial.

The originality of the contribution remains subject to further literature review and comparison with existing research.

---

**Research status:** Proposed direction. Research questions, experimental design and evaluation metrics remain subject to refinement before implementation.
