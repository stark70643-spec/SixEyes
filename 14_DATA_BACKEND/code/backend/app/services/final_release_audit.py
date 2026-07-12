"""Deterministic helpers for final repository release auditing."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class Severity(str, Enum):
    INFO = "INFO"
    WARNING = "WARNING"
    BLOCKER = "BLOCKER"


@dataclass(frozen=True)
class AuditFinding:
    finding_id: str
    category: str
    severity: Severity
    resolved: bool
    evidence: str


@dataclass(frozen=True)
class ReleaseDecision:
    status: str
    blocker_count: int
    warning_count: int
    unresolved_count: int


def decide_release(findings: list[AuditFinding]) -> ReleaseDecision:
    blockers = [
        item for item in findings
        if item.severity == Severity.BLOCKER and not item.resolved
    ]
    warnings = [
        item for item in findings
        if item.severity == Severity.WARNING and not item.resolved
    ]
    unresolved = [item for item in findings if not item.resolved]

    if blockers:
        status = "NOT_READY"
    elif warnings:
        status = "RELEASE_CANDIDATE_WITH_WARNINGS"
    else:
        status = "RELEASE_CANDIDATE"

    return ReleaseDecision(
        status=status,
        blocker_count=len(blockers),
        warning_count=len(warnings),
        unresolved_count=len(unresolved),
    )


def freeze_ready(*, candidate_count: int, unresolved_blockers: int) -> bool:
    return candidate_count == 0 and unresolved_blockers == 0


def implementation_complete(*, documented_components: int, production_components: int) -> bool:
    """Architecture completeness is intentionally not production completeness."""
    if documented_components < 0 or production_components < 0:
        raise ValueError("component counts cannot be negative")
    return documented_components > 0 and production_components >= documented_components
