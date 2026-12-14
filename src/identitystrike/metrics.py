"""Evaluation metrics against independently recorded binary ground truth."""
from __future__ import annotations
from typing import Any


def evaluate_findings(
    predictions: list[dict[str, Any]],
    ground_truth: list[dict[str, Any]],
    *,
    key: str = "scenario_id",
) -> dict[str, Any]:
    """Compute binary precision/recall/F1 using unique keys and explicit labels.

    Both files must contain {key, relevant: bool}. Missing, duplicate, or empty
    datasets fail closed rather than silently producing misleading scores.
    """
    def index(records: list[dict[str, Any]], label: str) -> dict[str, bool]:
        output: dict[str, bool] = {}
        for number, item in enumerate(records, 1):
            identifier = item.get(key)
            relevant = item.get("relevant")
            if not isinstance(identifier, str) or not identifier.strip():
                raise ValueError(f"{label} record {number}: {key} must be a non-empty string")
            if not isinstance(relevant, bool):
                raise ValueError(f"{label} record {number}: relevant must be boolean")
            if identifier in output:
                raise ValueError(f"{label}: duplicate {key}: {identifier}")
            output[identifier] = relevant
        return output

    predicted = index(predictions, "prediction")
    truth = index(ground_truth, "ground_truth")
    if not truth:
        raise ValueError("evaluation dataset must contain at least one scenario")
    if set(predicted) != set(truth):
        missing = sorted(set(truth) - set(predicted))
        extra = sorted(set(predicted) - set(truth))
        raise ValueError(f"prediction/ground-truth key mismatch; missing={missing}; extra={extra}")
    tp = sum(predicted[k] and truth[k] for k in truth)
    fp = sum(predicted[k] and not truth[k] for k in truth)
    fn = sum(not predicted[k] and truth[k] for k in truth)
    tn = sum(not predicted[k] and not truth[k] for k in truth)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "sample_count": len(truth), "true_positive": tp, "false_positive": fp,
        "false_negative": fn, "true_negative": tn,
        "accuracy": (tp + tn) / len(truth) if truth else 0.0,
        "precision": precision, "recall": recall, "f1": f1,
        "limitations": [
            "Metrics are meaningful only when ground truth is independently established.",
            "This function evaluates binary scenario labels; it does not establish causal attribution."
        ]
    }
