"""Deterministic Historical Data quality aggregation."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Check:
    check_id: str
    result: str
    severity: str
    weight: float


@dataclass(frozen=True)
class QualityResult:
    score: float
    state: str
    critical_failure: bool
    warnings: tuple[str, ...]


def aggregate_quality(checks: list[Check]) -> QualityResult:
    if not checks:
        return QualityResult(
            score=0.0,
            state="UNKNOWN",
            critical_failure=False,
            warnings=("NO_QUALITY_CHECKS",),
        )
    if any(check.weight < 0 for check in checks):
        raise ValueError("quality weights cannot be negative")
    total_weight = sum(check.weight for check in checks)
    if total_weight <= 0:
        raise ValueError("total quality weight must be positive")

    critical_failure = any(
        check.result == "FAIL" and check.severity == "CRITICAL"
        for check in checks
    )
    value = {
        "PASS": 1.0,
        "WARNING": 0.6,
        "FAIL": 0.0,
        "NOT_APPLICABLE": 1.0,
        "UNKNOWN": 0.0,
    }
    unknown_results = [
        check.result for check in checks if check.result not in value
    ]
    if unknown_results:
        raise ValueError(f"unknown check results: {unknown_results}")

    score = 100.0 * sum(
        value[check.result] * check.weight for check in checks
    ) / total_weight

    warnings = tuple(sorted(
        check.check_id
        for check in checks
        if check.result in {"WARNING", "UNKNOWN"}
    ))

    if critical_failure:
        state = "FAIL"
    elif any(check.result == "FAIL" for check in checks):
        state = "FAIL"
    elif warnings:
        state = "PASS_WITH_WARNINGS"
    else:
        state = "PASS"

    return QualityResult(
        score=score,
        state=state,
        critical_failure=critical_failure,
        warnings=warnings,
    )
