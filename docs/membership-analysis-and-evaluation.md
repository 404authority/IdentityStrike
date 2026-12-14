# Membership-chain analysis and experiment scoring

## Membership chain command

The graph command follows exported direct group-membership edges from an identity to a group explicitly designated by the researcher as a privileged target.

```powershell
identitystrike membership-paths `
  --identities evidence\identities.jsonl `
  --relationships evidence\relationships.jsonl `
  --privileged-group-id 'ad-<target-group-object-guid>' `
  --max-depth 8 `
  --output derived\membership-paths.jsonl
```

The target group ID must be copied from the corresponding identity record. The tool does not guess which groups are privileged. Multiple target groups can be supplied by repeating `--privileged-group-id`.

**Interpretation boundary:** output means only that a chain of recorded direct `member_of` edges connects the starting identity to the specified group in the supplied snapshot. It does not establish effective permissions, privilege use, exploitability, access to a resource, or a viable attack path. This prototype does not parse ACLs, trusts, GPOs, delegation, sessions, local group membership, or resource permissions.

## Scoring investigation results

Prepare two JSONL files with the same unique scenario IDs and boolean `relevant` labels. See evaluation-input-format.md for the schema and ground-truth rules.

```powershell
identitystrike evaluate --predictions results\condition-c.jsonl --ground-truth experiment\ground-truth.jsonl --output results\condition-c-metrics.json
```

Run separately for Conditions A, B, and C against the same scenario set. Preserve the raw predictions, ground truth, tool version, configuration, and output hashes. Report counts alongside rates; do not compare runs with different scenario populations without explaining the difference.

The metrics module calculates binary accuracy, precision, recall, F1, and the confusion matrix. The `compare` command adds paired class-stratified bootstrap confidence intervals for condition metrics and pairwise differences. These are descriptive uncertainty summaries, not p-values or proof of equivalence. Analyst time and evidence completeness remain separate outcomes and must be recorded using the pre-defined worksheet. See [statistical comparison protocol](../research/09-statistical-comparison-protocol.md).
