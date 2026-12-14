# Statistical comparison protocol

## Purpose

The `identitystrike compare` command provides descriptive metrics and paired uncertainty intervals for the three predeclared investigation conditions. It is intended to support analysis after the experiment has been run; it does not create ground truth, verify evidence equivalence, or decide whether the research hypothesis is supported.

## Required inputs

- One independently prepared ground-truth JSONL file.
- One prediction JSONL file for Condition A.
- One prediction JSONL file for Condition B.
- One prediction JSONL file for Condition C.
- Exactly one binary prediction per scenario and exactly the same scenario IDs in all four files.

Each record contains a unique `scenario_id` and boolean `relevant`. The ground-truth file must be frozen before analysts' findings are scored. Prediction labels must reflect the predeclared scenario-level decision rule.

## Point estimates

For each condition the command reports:

- Accuracy = (TP + TN) / N
- Precision = TP / (TP + FP)
- Recall = TP / (TP + FN)
- F1 = harmonic mean of precision and recall

A zero denominator is reported as 0.0. Always inspect the confusion matrix and class distribution; a single aggregate score can hide important errors.

## Paired class-stratified bootstrap

The command draws bootstrap samples separately from the positive and negative ground-truth classes, preserving each class's observed sample count. The same sampled scenario indices are used for A, B, and C in each resample. This paired design estimates uncertainty in the difference between conditions while preserving the within-scenario comparison.

The default is 5,000 resamples, a 95% percentile interval, and random seed 2026. The seed and resample count are included in the output for reproducibility. Pairwise differences are defined as right-hand condition minus left-hand condition (B−A, C−A, and C−B).

## Interpretation rules

1. Report the number of scenarios and positive/negative class counts with every result.
2. Report point estimates and intervals; do not report only a ranking.
3. Do not treat an interval crossing zero as proof of equivalence.
4. Do not treat an interval excluding zero as proof of generalisable superiority, especially with a small or selected scenario set.
5. The implementation does not calculate p-values or perform a confirmatory hypothesis test.
6. Do not use multiple events from one scenario as independent samples unless the study design explicitly justifies that unit of analysis.
7. Investigation time, evidence completeness, and analyst confidence are separate outcomes and should be analysed separately.
8. Document scenario failures, missing telemetry, condition leakage, deviations, and analyst-order effects.

## Limitations

Bootstrap intervals assume the observed scenarios provide a meaningful basis for resampling. Class stratification preserves observed class counts but does not repair scenario-selection bias, non-independence, poor ground truth, or inadequate sample size. When only a handful of scenarios are available, intervals may be unstable or uninformative. The output is exploratory descriptive analysis, not statistical proof.

No actual A/B/C results are included in this repository. Synthetic fixtures and unit tests are software checks only.
