"""Conservative source and event confidence helpers."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class ConfidenceInputs:
    source_authority: Decimal
    original_source_quality: Decimal
    independence_quality: Decimal
    timestamp_quality: Decimal
    source_health: Decimal
    conflict_penalty: Decimal = Decimal("0")


def conservative_confidence(inputs: ConfidenceInputs) -> Decimal:
    values = (
        inputs.source_authority,
        inputs.original_source_quality,
        inputs.independence_quality,
        inputs.timestamp_quality,
        inputs.source_health,
    )
    if any(value < 0 or value > 1 for value in values):
        raise ValueError("confidence inputs must be within [0, 1]")
    if inputs.conflict_penalty < 0 or inputs.conflict_penalty > 1:
        raise ValueError("conflict penalty must be within [0, 1]")
    ceiling = min(values)
    return max(Decimal("0"), ceiling - inputs.conflict_penalty)
