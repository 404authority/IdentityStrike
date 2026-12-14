# Synthetic examples

All records in `data/examples/` are invented fixtures. They are not collected from Windows, are not representative of a real organisation, and must never be cited as experimental findings.

Run the in-memory processing walkthrough from the repository root after installing the package:

```powershell
python examples\synthetic_pipeline_demo.py
```

The script loads the sample event, identity, and relationship JSONL files; validates and normalises timestamps; correlates shared identity references; enriches the correlation from the synthetic directory snapshot; and traverses a selected group-membership chain. It prints a summary to the terminal and does not write or modify evidence files.

The selected group is only a fixture target. A membership chain does not prove effective access, privilege use, compromise, or exploitability.

Replace fixture data only with authorised laboratory exports. Keep original evidence and directory snapshots in encrypted private storage; do not commit them to the public repository.
