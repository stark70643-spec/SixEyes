"""Deterministic alpha-decay and survivability assessment."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class DecayDimension:
    name: str
    deterioration: Decimal
    weight: Decimal
    critical: bool = False


@dataclass(frozen=True)
class DecayResult:
    decay_score: Decimal
    survivability_score: Decimal
    state: str
    recommended_action: str


def assess_decay(
    *,
    dimensions: list[DecayDimension],
    baseline_survivability: Decimal,
) -> DecayResult:
    if baseline_survivability < 0 or baseline_survivability > 100:
        raise ValueError("baseline survivability must be in [0, 100]")
    if not dimensions:
        return DecayResult(
            decay_score=Decimal("0"),
            survivability_score=baseline_survivability,
            state="UNKNOWN",
            recommended_action="REVIEW",
        )
    for item in dimensions:
        if item.deterioration < 0 or item.deterioration > 100:
            raise ValueError("deterioration must be in [0, 100]")
        if item.weight < 0:
            raise ValueError("weight cannot be negative")
    total_weight = sum((item.weight for item in dimensions), Decimal("0"))
    if total_weight <= 0:
        raise ValueError("total weight must be positive")
    weighted = sum(
        item.deterioration * item.weight
        for item in dimensions
    ) / total_weight
    critical = max(
        (item.deterioration for item in dimensions if item.critical),
        default=Decimal("0"),
    )
    decay_score = max(weighted, critical)
    survivability = max(
        Decimal("0"),
        baseline_survivability - decay_score,
    )

    if decay_score >= Decimal("80"):
        state, action = "QUARANTINED", "BLOCK_NEW_PRODUCTION"
    elif decay_score >= Decimal("60"):
        state, action = "DECAYED", "REVALIDATION_REQUIRED"
    elif decay_score >= Decimal("40"):
        state, action = "DEGRADED", "REDUCE_SCOPE"
    elif decay_score >= Decimal("20"):
        state, action = "WATCH", "INCREASE_MONITORING"
    else:
        state, action = "HEALTHY", "NORMAL"

    return DecayResult(
        decay_score=decay_score,
        survivability_score=survivability,
        state=state,
        recommended_action=action,
    )
