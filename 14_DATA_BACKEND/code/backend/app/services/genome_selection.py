"""Deterministic Genome survivor selection with diversity controls."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class GenomeCandidate:
    genome_id: str
    validation_score: Decimal
    survivability_score: Decimal
    failure_memory_penalty: Decimal
    cluster_id: str
    hard_failure: bool = False


def select_survivors(
    *,
    candidates: list[GenomeCandidate],
    maximum_survivors: int,
    maximum_per_cluster: int,
) -> list[str]:
    if maximum_survivors < 0 or maximum_per_cluster <= 0:
        raise ValueError("invalid selection limits")

    eligible = [
        item for item in candidates
        if not item.hard_failure
    ]
    for item in eligible:
        values = (
            item.validation_score,
            item.survivability_score,
            item.failure_memory_penalty,
        )
        if any(value < 0 or value > 100 for value in values):
            raise ValueError("candidate values must be in [0, 100]")

    def score(item: GenomeCandidate) -> Decimal:
        return (
            Decimal("0.65") * item.validation_score
            + Decimal("0.35") * item.survivability_score
            - item.failure_memory_penalty
        )

    ranked = sorted(
        eligible,
        key=lambda item: (score(item), item.genome_id),
        reverse=True,
    )

    selected: list[str] = []
    cluster_counts: dict[str, int] = {}
    for item in ranked:
        if len(selected) >= maximum_survivors:
            break
        count = cluster_counts.get(item.cluster_id, 0)
        if count >= maximum_per_cluster:
            continue
        selected.append(item.genome_id)
        cluster_counts[item.cluster_id] = count + 1
    return selected
