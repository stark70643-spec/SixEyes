"""Conservative deterministic Account-rule evaluation.

Architecture-stage implementation.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class RuleCheck:
    rule_id: str
    passed: bool
    critical: bool
    reason_code: str
    warning: str | None = None


@dataclass(frozen=True)
class AccountRuleResult:
    decision: str
    blocking_reasons: tuple[str, ...]
    warnings: tuple[str, ...]


def evaluate_rule_checks(checks: list[RuleCheck]) -> AccountRuleResult:
    if not checks:
        return AccountRuleResult(
            decision="REVIEW_REQUIRED",
            blocking_reasons=("NO_RULE_CHECKS",),
            warnings=(),
        )

    critical_failures = sorted({
        check.reason_code
        for check in checks
        if check.critical and not check.passed
    })
    warnings = tuple(sorted({
        check.warning
        for check in checks
        if check.warning
    }))

    if critical_failures:
        return AccountRuleResult(
            decision="BLOCK",
            blocking_reasons=tuple(critical_failures),
            warnings=warnings,
        )

    noncritical_failures = sorted({
        check.reason_code
        for check in checks
        if not check.critical and not check.passed
    })
    if noncritical_failures or warnings:
        return AccountRuleResult(
            decision="ALLOW_WITH_CAUTION",
            blocking_reasons=tuple(noncritical_failures),
            warnings=warnings,
        )

    return AccountRuleResult(
        decision="ALLOW",
        blocking_reasons=(),
        warnings=(),
    )


def utc_now() -> datetime:
    return datetime.now(timezone.utc)
