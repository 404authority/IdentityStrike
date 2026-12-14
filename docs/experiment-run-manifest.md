# Experiment run manifest

Use `identitystrike record-run` after preparing an experiment's input and output artifacts. The command hashes each file with SHA-256 and writes a JSON manifest containing a run ID, UTC creation time, condition label, software version, caller-supplied parameters, file basenames, sizes, and hashes.

Example (PowerShell):

```powershell
identitystrike record-run --condition B `
  --artifact event_input=derived\events-normalised.jsonl `
  --artifact correlations=derived\correlations.jsonl `
  --parameter window_seconds=300 `
  --notes "Synthetic workflow rehearsal" `
  --output private-evidence\run-manifest.json
```

Repeat with `--condition A` or `--condition C` for the corresponding investigation condition. Use the same underlying scenario evidence and independently prepared ground-truth labels when conducting the controlled comparison. The command does not itself enforce experimental equivalence.

## Interpretation and privacy

- The manifest records only the basename, byte size, and SHA-256 digest; it does not embed artifact contents or absolute paths.
- A digest can later detect file changes, but does not prove collection provenance, collection time, authenticity, or completeness.
- File names and hashes may still disclose sensitive metadata. Keep manifests with protected evidence and review them before publication.
- Do not place raw logs, directory exports, real account names, or sensitive hashes in the public repository.
- Use a separate, immutable ground-truth record. Do not derive labels from the output being evaluated.
- A manifest is provenance support, not a substitute for an analyst log, collection checklist, or independent ground-truth process.
