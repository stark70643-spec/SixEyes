"""Deterministic plugin/model option comparison."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Option:
    option_id: str
    hard_requirements_met: bool
    capability_fit: Decimal
    reliability: Decimal
    licensing_fit: Decimal
    security_fit: Decimal
    cost_fit: Decimal
    migration_fit: Decimal
    unknown_count: int


@dataclass(frozen=True)
class RankedOption:
    option_id: str
    score: Decimal
    confidence: Decimal


def rank_options(options: list[Option]) -> list[RankedOption]:
    ranked: list[RankedOption] = []
    for option in options:
        values = (
            option.capability_fit,
            option.reliability,
            option.licensing_fit,
            option.security_fit,
            option.cost_fit,
            option.migration_fit,
        )
        if any(value < 0 or value > 1 for value in values):
            raise ValueError("comparison values must be in [0, 1]")
        if option.unknown_count < 0:
            raise ValueError("unknown_count cannot be negative")
        if not option.hard_requirements_met:
            continue
        score = (
            Decimal("0.30") * option.capability_fit
            + Decimal("0.20") * option.reliability
            + Decimal("0.15") * option.licensing_fit
            + Decimal("0.15") * option.security_fit
            + Decimal("0.10") * option.cost_fit
            + Decimal("0.10") * option.migration_fit
        )
        confidence = max(
            Decimal("0"),
            Decimal("1") - Decimal(option.unknown_count) * Decimal("0.10"),
        )
        ranked.append(RankedOption(
            option_id=option.option_id,
            score=score,
            confidence=confidence,
        ))
    return sorted(
        ranked,
        key=lambda item: (item.score, item.confidence, item.option_id),
        reverse=True,
    )
