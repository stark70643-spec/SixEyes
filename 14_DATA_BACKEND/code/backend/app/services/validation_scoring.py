"""Conservative Strategy/Genome validation scoring."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Dimension:
    name: str
    score: Decimal
    weight: Decimal
    critical: bool = False


@dataclass(frozen=True)
class ValidationScore:
    aggregate_score: Decimal
    confidence_ceiling: Decimal
    status: str
    reason_codes: tuple[str, ...]


def score_validation(
    *,
    dimensions: list[Dimension],
    hard_failures: tuple[str, ...] = (),
    pass_threshold: Decimal = Decimal("75"),
    warning_threshold: Decimal = Decimal("65"),
) -> ValidationScore:
    if not dimensions:
        return ValidationScore(
            aggregate_score=Decimal("0"),
            confidence_ceiling=Decimal("0"),
            status="UNKNOWN",
            reason_codes=("NO_DIMENSIONS",),
        )
    for item in dimensions:
        if item.score < 0 or item.score > 100:
            raise ValueError("dimension score must be within [0, 100]")
        if item.weight < 0:
            raise ValueError("weight cannot be negative")
    total_weight = sum((item.weight for item in dimensions), Decimal("0"))
    if total_weight <= 0:
        raise ValueError("total weight must be positive")

    weighted = sum(
        item.score * item.weight
        for item in dimensions
    ) / total_weight
    critical_scores = [
        item.score for item in dimensions if item.critical
    ]
    ceiling = min(critical_scores) if critical_scores else Decimal("100")
    aggregate = min(weighted, ceiling)

    if hard_failures:
        return ValidationScore(
            aggregate_score=aggregate,
            confidence_ceiling=ceiling,
            status="FAIL",
            reason_codes=tuple(sorted(hard_failures)),
        )
    if aggregate >= pass_threshold:
        status = "PASS"
    elif aggregate >= warning_threshold:
        status = "PASS_WITH_WARNINGS"
    else:
        status = "FAIL"
    return ValidationScore(
        aggregate_score=aggregate,
        confidence_ceiling=ceiling,
        status=status,
        reason_codes=(),
    )
