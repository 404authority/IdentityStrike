from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from identitystrike.cli import main


def make_event(record_id: str, minute: int) -> dict:
    return {
        "event_record_id": record_id,
        "event_source": "synthetic",
        "event_id": 4624,
        "timestamp_utc": f"2026-01-01T00:{minute:02d}:00Z",
        "computer_name": "WKS01",
        "subject": {"account_name": "alice", "account_sid": "S-1-5-21-100", "domain": "LAB"},
    }


class CliTests(unittest.TestCase):
    def test_validate_and_correlate_commands(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "events.jsonl"
            normalised = root / "normalised.jsonl"
            correlations = root / "correlations.jsonl"
            source.write_text(
                "\n".join(json.dumps(item) for item in [make_event("e1", 0), make_event("e2", 1)]) + "\n",
                encoding="utf-8",
            )
            self.assertEqual(main(["validate-events", str(source), "--output", str(normalised)]), 0)
            self.assertEqual(main(["correlate", str(normalised), "--output", str(correlations)]), 0)
            result = [json.loads(line) for line in correlations.read_text(encoding="utf-8").splitlines()]
            self.assertEqual(result[0]["event_record_ids"], ["e1", "e2"])

    def test_evaluate_command_writes_metrics(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            predictions = root / "predictions.jsonl"
            truth = root / "truth.jsonl"
            output = root / "metrics.json"
            predictions.write_text('{"scenario_id":"s1","relevant":true}\n', encoding="utf-8")
            truth.write_text('{"scenario_id":"s1","relevant":true}\n', encoding="utf-8")
            self.assertEqual(main(["evaluate", "--predictions", str(predictions), "--ground-truth", str(truth), "--output", str(output)]), 0)
            self.assertEqual(json.loads(output.read_text(encoding="utf-8"))["f1"], 1.0)

    def test_record_run_command_writes_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            artifact = root / "input.jsonl"
            output = root / "manifest.json"
            artifact.write_text('{"synthetic":true}\n', encoding="utf-8")
            self.assertEqual(main([
                "record-run", "--condition", "A", "--artifact", f"input={artifact}",
                "--parameter", "dataset=synthetic", "--output", str(output),
            ]), 0)
            manifest = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(manifest["condition"], "A")
            self.assertEqual(manifest["artifacts"][0]["filename"], "input.jsonl")

    def test_invalid_jsonl_returns_error_code(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "broken.jsonl"
            source.write_text("{not-json}\n", encoding="utf-8")
            self.assertEqual(main(["validate-events", str(source)]), 2)


if __name__ == "__main__":
    unittest.main()
