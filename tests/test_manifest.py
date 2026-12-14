from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from identitystrike.manifest import create_run_manifest, write_run_manifest


class ManifestTests(unittest.TestCase):
    def test_records_hash_without_absolute_path(self):
        with tempfile.TemporaryDirectory() as directory:
            artifact = Path(directory) / "events.jsonl"
            artifact.write_text('{"event_id":4624}\n', encoding="utf-8")
            result = create_run_manifest(
                condition="B",
                artifacts=[f"event_input={artifact}"],
                parameters=["window_seconds=300"],
            )
            item = result["artifacts"][0]
            self.assertEqual(item["filename"], "events.jsonl")
            self.assertEqual(len(item["sha256"]), 64)
            self.assertNotIn(str(directory), json.dumps(result))
            self.assertEqual(result["parameters"]["window_seconds"], "300")

    def test_rejects_duplicate_roles_and_bad_condition(self):
        with tempfile.TemporaryDirectory() as directory:
            artifact = Path(directory) / "x.txt"
            artifact.write_text("x", encoding="utf-8")
            with self.assertRaises(ValueError):
                create_run_manifest(condition="D", artifacts=[f"input={artifact}"])
            with self.assertRaises(ValueError):
                create_run_manifest(condition="A", artifacts=[f"input={artifact}", f"input={artifact}"])

    def test_writes_json_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            artifact = Path(directory) / "x.txt"
            artifact.write_text("x", encoding="utf-8")
            output = Path(directory) / "out" / "manifest.json"
            manifest = create_run_manifest(condition="C", artifacts=[f"input={artifact}"])
            write_run_manifest(output, manifest)
            self.assertEqual(json.loads(output.read_text(encoding="utf-8"))["condition"], "C")


if __name__ == "__main__":
    unittest.main()
