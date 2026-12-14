# Analyst worksheet and scoring rubric

This worksheet is completed separately for each scenario and each condition (A, B, and C). Keep the ground-truth file separate from analysts until scoring is complete. Use synthetic lab identities only.

## Run identification

| Field | Value |
|---|---|
| Experiment ID | |
| Scenario ID | |
| Condition (A/B/C) | |
| Analyst ID (pseudonym) | |
| Start time (UTC) | |
| End time (UTC) | |
| Evidence manifest/run ID | |
| Tool/software versions | |

## Analyst finding

| Field | Recorded value |
|---|---|
| Relevant activity identified? (yes/no/uncertain) | |
| Identity or identities identified | |
| Host or hosts identified | |
| Event IDs and record references | |
| Relationship evidence used (if applicable) | |
| Explanation and alternative interpretations | |
| Confidence (low/medium/high) | |
| Evidence gaps or telemetry limitations | |
| Investigation time (seconds) | |

## Completeness rubric

Score each dimension as 0 (not identified or unsupported), 1 (partially identified or weakly supported), or 2 (correctly identified and evidence-supported). Mark N/A only when the dimension is genuinely outside the scenario's ground-truth scope.

| Dimension | Score (0–2/N/A) | Evidence reference and rationale |
|---|---:|---|
| Relevant activity classification | | |
| Principal identity | | |
| Target identity or resource | | |
| Relevant host/system | | |
| Sequence or temporal relationship | | |
| Supporting evidence traceability | | |
| Limitations and uncertainty stated | | |

Do not compare raw totals across scenarios with different applicable dimensions unless scores are normalised using a predeclared rule.

## Post-run review

- Was the analyst exposed to ground truth before recording the finding? If yes, flag the run as compromised.
- Was the same underlying evidence available across conditions? If no, document the deviation.
- Were tool failures, missing events, or collection errors observed?
- Did the analyst use information prohibited by the assigned condition?
- Were deviations recorded before reviewing aggregate results?

## Scoring safeguards

1. Freeze scenario definitions, labels, and scoring rules before analysis.
2. Use identical scenario IDs and independently maintained ground truth across conditions.
3. Keep analyst-facing evidence condition-appropriate; do not leak identity enrichment into A or B.
4. Record unsuccessful, incomplete, and uncertain investigations; do not silently discard them.
5. Treat investigation time and completeness as separate outcomes.
6. Report sample size and class balance alongside precision, recall, and F1.
7. With small samples, present descriptive results and uncertainty; do not imply statistical significance.
8. Do not interpret a membership chain as proof of effective access or exploitability.
