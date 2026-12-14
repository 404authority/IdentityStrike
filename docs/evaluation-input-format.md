# Evaluation input format

Both prediction and ground-truth files are JSON Lines with exactly one record per scenario key.

Example:

```json
{"scenario_id":"scenario-001","relevant":true}
{"scenario_id":"scenario-002","relevant":false}
```

The key sets must match exactly and each key must be unique. The evaluator reports TP, FP, FN, TN, accuracy, precision, recall, and F1. It deliberately refuses empty, mismatched, or duplicate samples.

Ground truth must be established independently of the method being evaluated (for example, from a controlled experiment log and a pre-written scenario definition). Do not derive labels from the same output being scored. Report sample size and uncertainty; do not compare scores from different scenario sets as if they were equivalent. Zero-denominator precision/recall is reported as 0.0 and should be discussed explicitly.

## Comparing Conditions A, B, and C

Use the same ground-truth file and one prediction file per condition:

```powershell
identitystrike compare `
  --ground-truth private-evidence\ground-truth.jsonl `
  --condition-a results\condition-a.jsonl `
  --condition-b results\condition-b.jsonl `
  --condition-c results\condition-c.jsonl `
  --resamples 5000 `
  --seed 2026 `
  --output private-evidence\comparison.json
```

The command requires identical scenario IDs in all three prediction files and the ground-truth file. It reports condition-level metrics and paired differences (right-hand condition minus left-hand condition) for A vs B, A vs C, and B vs C.

Uncertainty intervals use a deterministic, class-stratified paired percentile bootstrap. Within each resample, the same sampled scenarios are used for all three conditions; sampling is performed separately within positive and negative ground-truth classes to preserve the observed class counts. The default is 5,000 resamples and a 95% interval. Change the seed only when intentionally creating a separate reproducible analysis run.

These intervals are descriptive uncertainty summaries, not p-values, hypothesis tests, or proof of equivalence. Small scenario sets, selection bias, class imbalance, and analyst effects can still undermine inference. The method does not correct for non-independent scenarios or verify that each condition received equivalent evidence. A confidence interval crossing zero does not prove that two conditions are equivalent.

These metrics are only one part of the study. Also record investigation time, evidence completeness, false-positive explanations, telemetry gaps, and analyst notes using a pre-defined rubric.
