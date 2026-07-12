"""Deterministic engine/capability health scoring."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class HealthResult:
    score: Decimal
    state: str
    blocking_reasons: tuple[str, ...]


CRITICAL_KEYS = {
    "correctness",
    "security_health",
    "licensing_health",
    "dependency_health",
}


def calculate_health(
    *,
    dimensions: dict[str, Decimal],
    weights: dict[str, Decimal],
    hard_failures: tuple[str, ...] = (),
) -> HealthResult:
    if not dimensions:
        raise ValueError("health dimensions cannot be empty")
    if set(dimensions) != set(weights):
        raise ValueError("dimensions and weights must have identical keys")
    if any(value < 0 or value > 1 for value in dimensions.values()):
        raise ValueError("health dimensions must be within [0, 1]")
    if any(value < 0 for value in weights.values()):
        raise ValueError("health weights cannot be negative")
    total_weight = sum(weights.values(), Decimal("0"))
    if total_weight <= 0:
        raise ValueError("total health weight must be positive")

    if hard_failures:
        return HealthResult(
            score=Decimal("0"),
            state="BLOCKED",
            blocking_reasons=tuple(sorted(hard_failures)),
        )

    weighted = sum(
        dimensions[name] * weights[name]
        for name in dimensions
    ) / total_weight
    critical_values = [
        dimensions[name]
        for name in CRITICAL_KEYS
        if name in dimensions
    ]
    critical_ceiling = min(critical_values) if critical_values else Decimal("1")
    score = min(weighted, critical_ceiling) * Decimal("100")

    if score >= Decimal("85"):
        state = "HEALTHY"
    elif score >= Decimal("65"):
        state = "DEGRADED"
    elif score >= Decimal("40"):
        state = "PAUSED"
    else:
        state = "BLOCKED"

    reasons = ()
    if state in {"PAUSED", "BLOCKED"}:
        reasons = ("HEALTH_BELOW_PRODUCTION_THRESHOLD",)
    return HealthResult(
        score=score,
        state=state,
        blocking_reasons=reasons,
    )
