# Methodology and analysis protocol

## Experimental comparison

- **A — Event-only:** investigators receive the event records permitted by the protocol, without correlation or AD relationship context.
- **B — Correlated events:** investigators receive the same event evidence plus the documented event-correlation output.
- **C — Identity-enriched:** investigators receive the same correlated event evidence plus the directory snapshot and explicitly labelled membership-chain context.

Use the same underlying experiment scenarios and independently prepared ground truth for all conditions. Randomise or counterbalance condition order where feasible to reduce learning effects. Keep scenario difficulty and evidence windows comparable.

## Ground truth

For each scenario, record before evaluating outputs: scenario ID, intended activity, whether the activity is in-scope/relevant, expected identities and systems, expected event evidence, expected directory relationships, execution time window, and known telemetry gaps. Ground truth must come from the controlled experiment record, not from the detection output being scored.

## Outcomes

Primary quantitative outcomes:
- Precision, recall, and F1 per condition on an identical scenario set.
- True/false positives and false negatives, with raw counts.
- Investigation time per scenario, measured using a consistent start/stop rule.

Secondary qualitative outcomes:
- Evidence completeness and traceability.
- Whether identity context changes interpretation correctly or incorrectly.
- False-positive explanations, missed evidence, and analyst uncertainty.
- Data quality, snapshot age, and telemetry coverage.

Report per-scenario results as well as aggregates. Include denominators and do not treat a high F1 on a small synthetic sample as proof of real-world effectiveness. If the sample size permits, report confidence intervals and suitable paired comparisons; otherwise state that the study is exploratory.

## Threats to validity

- **Snapshot timing:** AD state at collection may differ from state at event time.
- **Incomplete model:** membership edges alone omit ACLs, delegation, trusts, GPOs, local groups, sessions, and resource permissions.
- **Telemetry coverage:** audit policy, event forwarding, retention, and collector permissions affect observed evidence.
- **Scenario bias:** a small set of scripted scenarios may not represent production activity.
- **Analyst effects:** experience, order, and familiarity can influence time and interpretation.
- **Label leakage:** ground truth or condition-specific clues can bias evaluation.
- **Correlation ambiguity:** shared identity and temporal proximity do not establish causal relationships or malicious intent.

## Reproducibility and privacy

Assign each run a unique ID. Preserve the scenario definition, collector versions, command parameters, timestamps, raw evidence, derived outputs, and SHA-256 hashes in the restricted evidence store. Public repository fixtures must remain synthetic. Do not publish live directory exports, real SIDs, account names, hostnames, or client evidence.


## Statistical analysis implementation

The repository includes an optional paired, class-stratified bootstrap comparison for Conditions A, B, and C. It requires the same unique scenario IDs in each condition and the independently prepared ground-truth file. It reports accuracy, precision, recall, F1, and paired percentile intervals for condition differences. This is a descriptive uncertainty procedure, not a p-value or proof of equivalence. See [the statistical comparison protocol](09-statistical-comparison-protocol.md) and [evaluation input format](../docs/evaluation-input-format.md).

No empirical values are reported until the controlled laboratory scenarios have been executed and independently scored.
