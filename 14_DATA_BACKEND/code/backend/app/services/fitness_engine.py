"""Deterministic multi-dimensional fitness helpers.

Architecture-stage implementation.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class MetricInput:
    name: str
    normalized_value: float | None
    weight: float
    hard_gate_passed: bool
    penalty: float = 0.0


@dataclass(frozen=True)
class FitnessResult:
    hard_gates_passed: bool
    composite_score: float | None
    contributions: dict[str, float]
    warnings: tuple[str, ...]


def weighted_fitness(metrics: list[MetricInput]) -> FitnessResult:
    if not metrics:
        raise ValueError("metrics cannot be empty")
    if any(metric.weight < 0 for metric in metrics):
        raise ValueError("weights cannot be negative")

    hard_gates_passed = all(metric.hard_gate_passed for metric in metrics)
    if not hard_gates_passed:
        return FitnessResult(
            hard_gates_passed=False,
            composite_score=None,
            contributions={},
            warnings=("One or more hard gates failed.",),
        )

    if any(metric.normalized_value is None for metric in metrics):
        return FitnessResult(
            hard_gates_passed=True,
            composite_score=None,
            contributions={},
            warnings=("One or more normalized metrics are missing.",),
        )

    total_weight = sum(metric.weight for metric in metrics)
    if total_weight <= 0:
        raise ValueError("total weight must be positive")

    contributions = {
        metric.name: (
            float(metric.normalized_value) * metric.weight - metric.penalty
        )
        for metric in metrics
    }
    composite = sum(contributions.values()) / total_weight
    return FitnessResult(
        hard_gates_passed=True,
        composite_score=composite,
        contributions=contributions,
        warnings=(),
    )
