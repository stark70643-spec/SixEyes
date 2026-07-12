"""Deterministic Genome mutation and crossover helpers.

Architecture-stage implementation for reproducibility tests.
"""

from __future__ import annotations

from dataclasses import dataclass
from random import Random
from typing import Any


@dataclass(frozen=True)
class NumericParameterSpec:
    minimum: float
    maximum: float
    step: float | None = None


def _clamp(value: float, spec: NumericParameterSpec) -> float:
    clamped = min(max(value, spec.minimum), spec.maximum)
    if spec.step is None:
        return clamped
    steps = round((clamped - spec.minimum) / spec.step)
    aligned = spec.minimum + steps * spec.step
    return min(max(aligned, spec.minimum), spec.maximum)


def mutate_numeric_uniform(
    *,
    genotype: dict[str, Any],
    parameter: str,
    spec: NumericParameterSpec,
    maximum_change: float,
    seed: int,
) -> dict[str, Any]:
    if parameter not in genotype:
        raise KeyError(parameter)
    if maximum_change < 0:
        raise ValueError("maximum_change cannot be negative")

    current = float(genotype[parameter])
    rng = Random(seed)
    change = rng.uniform(-maximum_change, maximum_change)
    mutated = dict(genotype)
    mutated[parameter] = _clamp(current + change, spec)
    return mutated


def uniform_crossover(
    *,
    parent_a: dict[str, Any],
    parent_b: dict[str, Any],
    seed: int,
) -> dict[str, Any]:
    if set(parent_a) != set(parent_b):
        raise ValueError("parents must have identical parameter keys")

    rng = Random(seed)
    child: dict[str, Any] = {}
    for key in sorted(parent_a):
        child[key] = parent_a[key] if rng.random() < 0.5 else parent_b[key]
    return child


def categorical_replace(
    *,
    genotype: dict[str, Any],
    parameter: str,
    allowed_values: list[Any],
    seed: int,
) -> dict[str, Any]:
    if not allowed_values:
        raise ValueError("allowed_values cannot be empty")
    if parameter not in genotype:
        raise KeyError(parameter)

    current = genotype[parameter]
    choices = [value for value in allowed_values if value != current]
    if not choices:
        return dict(genotype)

    rng = Random(seed)
    mutated = dict(genotype)
    mutated[parameter] = choices[rng.randrange(len(choices))]
    return mutated
