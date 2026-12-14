# Evaluation input format

Both prediction and ground-truth files are JSON Lines with exactly one record per scenario key.

Example:

```json
{"scenario_id":"scenario-001","relevant":true}
{"scenario_id":"scenario-002","relevant":false}
```

The key sets must match exactly and each key must be unique. The evaluator reports TP, FP, FN, TN, precision, recall, and F1. It deliberately refuses mismatched or duplicate samples.

Ground truth must be established independently of the method being evaluated (for example, from a controlled experiment log and a pre-written scenario definition). Do not derive labels from the same output being scored. Report sample size and uncertainty; do not compare scores from different scenario sets as if they were equivalent. Zero-denominator precision/recall is reported as 0.0 and should be discussed explicitly.

These metrics are only one part of the study. Also record investigation time, evidence completeness, false-positive explanations, telemetry gaps, and analyst notes using a pre-defined rubric.
