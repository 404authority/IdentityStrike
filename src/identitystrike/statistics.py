"""Paired, class-stratified bootstrap summaries for A/B/C comparisons."""
from __future__ import annotations

import math
import random
from typing import Any

from .metrics import evaluate_findings


_METRICS = ("accuracy", "precision", "recall", "f1")


def _scores(predicted: list[bool], truth: list[bool]) -> dict[str, float]:
    tp = sum(p and t for p, t in zip(predicted, truth))
    fp = sum(p and not t for p, t in zip(predicted, truth))
    fn = sum(not p and t for p, t in zip(predicted, truth))
    tn = sum(not p and not t for p, t in zip(predicted, truth))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "true_positive": tp,
        "false_positive": fp,
        "false_negative": fn,
        "true_negative": tn,
        "accuracy": (tp + tn) / len(truth),
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }


def _percentile(values: list[float], probability: float) -> float:
    ordered = sorted(values)
    position = (len(ordered) - 1) * probability
    lower = math.floor(position)
    upper = math.ceil(position)
    if lower == upper:
        return ordered[lower]
    fraction = position - lower
    return ordered[lower] * (1 - fraction) + ordered[upper] * fraction


def compare_conditions(
    ground_truth: list[dict[str, Any]],
    condition_predictions: dict[str, list[dict[str, Any]]],
    *,
    resamples: int = 5000,
    seed: int = 2026,
    confidence_level: float = 0.95,
) -> dict[str, Any]:
    """Compare A/B/C on identical scenario IDs using paired stratified bootstrap CIs.

    The bootstrap intervals are descriptive uncertainty summaries, not p-values
    or proof of equivalence. The same resampled scenarios are used for all
    conditions so pairwise differences remain paired.
    """
    if set(condition_predictions) != {"A", "B", "C"}:
        raise ValueError("condition_predictions must contain exactly A, B, and C")
    if resamples < 100:
        raise ValueError("resamples must be >= 100")
    if not 0.5 < confidence_level < 1:
        raise ValueError("confidence_level must be between 0.5 and 1")

    if not ground_truth:
        raise ValueError("ground_truth must contain at least one scenario")
    # Reuse strict validation for non-empty, unique IDs and boolean labels.
    for condition in ("A", "B", "C"):
        evaluate_findings(condition_predictions[condition], ground_truth)

    truth_index = {item["scenario_id"]: item["relevant"] for item in ground_truth}
    scenario_ids = [item["scenario_id"] for item in ground_truth]
    truth = [truth_index[scenario_id] for scenario_id in scenario_ids]
    predictions: dict[str, list[bool]] = {}
    observed: dict[str, dict[str, float]] = {}
    for condition in ("A", "B", "C"):
        indexed = {item["scenario_id"]: item["relevant"] for item in condition_predictions[condition]}
        predictions[condition] = [indexed[scenario_id] for scenario_id in scenario_ids]
        observed[condition] = _scores(predictions[condition], truth)

    positive_indices = [i for i, label in enumerate(truth) if label]
    negative_indices = [i for i, label in enumerate(truth) if not label]
    strata = [indices for indices in (positive_indices, negative_indices) if indices]
    rng = random.Random(seed)
    bootstrap: dict[str, dict[str, list[float]]] = {
        condition: {metric: [] for metric in _METRICS}
        for condition in ("A", "B", "C")
    }
    differences: dict[str, dict[str, list[float]]] = {
        f"{left}_vs_{right}": {metric: [] for metric in _METRICS}
        for left, right in (("A", "B"), ("A", "C"), ("B", "C"))
    }

    for _ in range(resamples):
        sampled_indices: list[int] = []
        for stratum in strata:
            sampled_indices.extend(rng.choice(stratum) for _ in range(len(stratum)))
        sampled_truth = [truth[i] for i in sampled_indices]
        sampled_scores = {
            condition: _scores([predictions[condition][i] for i in sampled_indices], sampled_truth)
            for condition in ("A", "B", "C")
        }
        for condition in ("A", "B", "C"):
            for metric in _METRICS:
                bootstrap[condition][metric].append(sampled_scores[condition][metric])
        for left, right in (("A", "B"), ("A", "C"), ("B", "C")):
            key = f"{left}_vs_{right}"
            for metric in _METRICS:
                differences[key][metric].append(sampled_scores[right][metric] - sampled_scores[left][metric])

    tail = (1 - confidence_level) / 2
    condition_results: dict[str, Any] = {}
    for condition in ("A", "B", "C"):
        condition_results[condition] = {
            "metrics": observed[condition],
            "confidence_intervals": {
                metric: [
                    _percentile(bootstrap[condition][metric], tail),
                    _percentile(bootstrap[condition][metric], 1 - tail),
                ]
                for metric in _METRICS
            },
        }

    paired_results: dict[str, Any] = {}
    for key, metric_samples in differences.items():
        left, right = key.split("_vs_")
        paired_results[key] = {
            "difference_direction": f"{right} minus {left}",
            "point_estimates": {
                metric: observed[right][metric] - observed[left][metric]
                for metric in _METRICS
            },
            "confidence_intervals": {
                metric: [
                    _percentile(metric_samples[metric], tail),
                    _percentile(metric_samples[metric], 1 - tail),
                ]
                for metric in _METRICS
            },
        }

    return {
        "sample_count": len(scenario_ids),
        "positive_scenarios": len(positive_indices),
        "negative_scenarios": len(negative_indices),
        "resamples": resamples,
        "seed": seed,
        "confidence_level": confidence_level,
        "bootstrap_method": "paired class-stratified percentile bootstrap",
        "conditions": condition_results,
        "paired_differences": paired_results,
        "limitations": [
            "Intervals are descriptive bootstrap uncertainty summaries, not p-values or proof of equivalence.",
            "Small scenario sets and rare or unrepresentative scenarios can produce unstable intervals.",
            "Class stratification preserves the observed class counts but does not correct scenario-selection bias.",
            "Ground truth must be independently established and hidden from investigators during scoring.",
            "The same scenario IDs are required across all conditions; this function does not verify equivalent evidence exposure.",
            "F1 is set to zero in a resample when both precision and recall are zero.",
        ],
    }
