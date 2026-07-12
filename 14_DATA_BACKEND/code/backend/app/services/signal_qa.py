"""Deterministic Signal QA aggregation."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Check:
    check_id: str
    passed: bool
    critical: bool
    reason_code: str
    warning: str | None = None


@dataclass(frozen=True)
class QAResult:
    result: str
    score: float
    blocking_reasons: tuple[str, ...]
    warnings: tuple[str, ...]


def aggregate_checks(checks: list[Check]) -> QAResult:
    if not checks:
        return QAResult(
            result="REVIEW_REQUIRED",
            score=0.0,
            blocking_reasons=("NO_QA_CHECKS",),
            warnings=(),
        )

    critical_failures = [
        check for check in checks if check.critical and not check.passed
    ]
    warnings = tuple(sorted({
        check.warning for check in checks if check.warning
    }))
    passed_count = sum(1 for check in checks if check.passed)
    score = 100.0 * passed_count / len(checks)

    if critical_failures:
        return QAResult(
            result="FAIL",
            score=score,
            blocking_reasons=tuple(sorted({
                check.reason_code for check in critical_failures
            })),
            warnings=warnings,
        )

    noncritical_failures = [
        check for check in checks if not check.critical and not check.passed
    ]
    if noncritical_failures or warnings:
        return QAResult(
            result="PASS_WITH_WARNINGS",
            score=score,
            blocking_reasons=(),
            warnings=warnings + tuple(sorted({
                check.reason_code for check in noncritical_failures
            })),
        )

    return QAResult(
        result="PASS",
        score=score,
        blocking_reasons=(),
        warnings=(),
    )
