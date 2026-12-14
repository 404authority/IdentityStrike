from __future__ import annotations

import unittest

from identitystrike.statistics import compare_conditions


class PairedBootstrapTests(unittest.TestCase):
    def setUp(self):
        self.truth = [
            {"scenario_id": "s1", "relevant": True},
            {"scenario_id": "s2", "relevant": True},
            {"scenario_id": "s3", "relevant": False},
            {"scenario_id": "s4", "relevant": False},
        ]
        self.predictions = {
            "A": [
                {"scenario_id": "s1", "relevant": True},
                {"scenario_id": "s2", "relevant": False},
                {"scenario_id": "s3", "relevant": True},
                {"scenario_id": "s4", "relevant": False},
            ],
            "B": [
                {"scenario_id": "s1", "relevant": True},
                {"scenario_id": "s2", "relevant": True},
                {"scenario_id": "s3", "relevant": False},
                {"scenario_id": "s4", "relevant": False},
            ],
            "C": [
                {"scenario_id": "s1", "relevant": True},
                {"scenario_id": "s2", "relevant": True},
                {"scenario_id": "s3", "relevant": False},
                {"scenario_id": "s4", "relevant": True},
            ],
        }

    def test_returns_condition_metrics_and_paired_intervals(self):
        result = compare_conditions(self.truth, self.predictions, resamples=200, seed=7)
        self.assertEqual(result["sample_count"], 4)
        self.assertEqual(result["conditions"]["B"]["metrics"]["f1"], 1.0)
        self.assertIn("B_vs_C", result["paired_differences"])
        interval = result["paired_differences"]["A_vs_B"]["confidence_intervals"]["f1"]
        self.assertLessEqual(interval[0], interval[1])

    def test_is_reproducible_for_same_seed(self):
        first = compare_conditions(self.truth, self.predictions, resamples=200, seed=99)
        second = compare_conditions(self.truth, self.predictions, resamples=200, seed=99)
        self.assertEqual(first, second)

    def test_rejects_mismatched_condition_scenario_ids(self):
        bad = {key: list(value) for key, value in self.predictions.items()}
        bad["C"] = bad["C"][:-1]
        with self.assertRaises(ValueError):
            compare_conditions(self.truth, bad, resamples=200)

    def test_rejects_too_few_resamples(self):
        with self.assertRaises(ValueError):
            compare_conditions(self.truth, self.predictions, resamples=20)


if __name__ == "__main__":
    unittest.main()
