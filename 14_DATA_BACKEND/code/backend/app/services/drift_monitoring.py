"""Deterministic relative-drift classification helper."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class DriftResult:
    absolute_change: Decimal
    relative_change: Decimal | None
    severity: str
    recommended_runtime_action: str


def classify_relative_drift(
    *,
    baseline: Decimal,
    current: Decimal,
    moderate_threshold: Decimal = Decimal("0.20"),
    high_threshold: Decimal = Decimal("0.40"),
    critical_threshold: Decimal = Decimal("0.70"),
) -> DriftResult:
    if moderate_threshold < 0:
        raise ValueError("thresholds cannot be negative")
    if not (moderate_threshold <= high_threshold <= critical_threshold):
        raise ValueError("drift thresholds must be ordered")

    absolute = current - baseline
    if baseline == 0:
        relative = None
        severity = "UNKNOWN"
        action = "REVIEW_REQUIRED"
    else:
        relative = abs(absolute / baseline)
        if relative >= critical_threshold:
            severity = "CRITICAL"
            action = "HALT_SCOPE"
        elif relative >= high_threshold:
            severity = "HIGH"
            action = "PAUSE_SCOPE"
        elif relative >= moderate_threshold:
            severity = "MODERATE"
            action = "DEGRADE_SCOPE"
        else:
            severity = "LOW"
            action = "MONITOR"

    return DriftResult(
        absolute_change=absolute,
        relative_change=relative,
        severity=severity,
        recommended_runtime_action=action,
    )
