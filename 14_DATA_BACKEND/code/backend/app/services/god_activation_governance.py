"""Deterministic God Engine supervisory activation decision."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


RESTRICTIVE_RUNTIME_STATES = {
    "BLOCKED",
    "HALTED",
    "QUARANTINED",
    "FROZEN",
    "UNKNOWN",
}

PAUSED_RUNTIME_STATES = {"PAUSED"}


@dataclass(frozen=True)
class TrustInput:
    evidence_id: str
    score: Decimal
    required: bool
    critical: bool
    usable: bool


@dataclass(frozen=True)
class HealthInput:
    scope_id: str
    score: Decimal
    state: str
    required: bool


@dataclass(frozen=True)
class ConflictInput:
    conflict_id: str
    severity: str
    state: str


@dataclass(frozen=True)
class GodActivationResult:
    decision: str
    god_score: Decimal
    confidence_ceiling: Decimal
    reason_codes: tuple[str, ...]
    warnings: tuple[str, ...]


def evaluate_god_activation(
    *,
    trust_inputs: list[TrustInput],
    health_inputs: list[HealthInput],
    conflicts: list[ConflictInput],
    runtime_states: list[str],
    hard_blocks: list[str],
    approval_threshold: Decimal = Decimal("80"),
    caution_threshold: Decimal = Decimal("65"),
) -> GodActivationResult:
    reasons: set[str] = set(hard_blocks)
    warnings: set[str] = set()

    restrictive = sorted(
        state for state in runtime_states
        if state in RESTRICTIVE_RUNTIME_STATES
    )
    if restrictive:
        reasons.update(f"RUNTIME_{state}" for state in restrictive)

    paused = sorted(
        state for state in runtime_states
        if state in PAUSED_RUNTIME_STATES
    )
    if paused:
        reasons.update(f"RUNTIME_{state}" for state in paused)

    unusable_required = [
        item for item in trust_inputs
        if item.required and not item.usable
    ]
    critical_unusable = [
        item for item in trust_inputs
        if item.critical and not item.usable
    ]
    if unusable_required:
        reasons.add("REQUIRED_EVIDENCE_UNUSABLE")
    if critical_unusable:
        reasons.add("CRITICAL_EVIDENCE_UNUSABLE")

    critical_conflicts = [
        item for item in conflicts
        if item.severity == "CRITICAL"
        and item.state not in {"RESOLVED", "RESOLVED_WITH_CAUTION"}
    ]
    if critical_conflicts:
        reasons.add("CRITICAL_CONFLICT_UNRESOLVED")

    blocking_health = [
        item for item in health_inputs
        if item.required
        and item.state in {
            "PAUSED", "BLOCKED", "HALTED",
            "QUARANTINED", "FROZEN", "UNKNOWN",
        }
    ]
    if blocking_health:
        reasons.add("REQUIRED_ENGINE_UNHEALTHY")

    trust_scores = [item.score * Decimal("100") for item in trust_inputs if item.usable]
    health_scores = [item.score for item in health_inputs]
    all_scores = trust_scores + health_scores
    confidence_ceiling = min(all_scores) if all_scores else Decimal("0")
    average = (
        sum(all_scores, Decimal("0")) / Decimal(len(all_scores))
        if all_scores else Decimal("0")
    )
    god_score = min(average, confidence_ceiling)

    if reasons:
        return GodActivationResult(
            decision="REJECT",
            god_score=god_score,
            confidence_ceiling=confidence_ceiling,
            reason_codes=tuple(sorted(reasons)),
            warnings=(),
        )

    degraded = [
        item for item in health_inputs
        if item.state == "DEGRADED"
    ]
    noncritical_unresolved = [
        item for item in conflicts
        if item.severity != "CRITICAL"
        and item.state not in {"RESOLVED", "RESOLVED_WITH_CAUTION"}
    ]
    if degraded:
        warnings.add("DEGRADED_ENGINE_HEALTH")
    if noncritical_unresolved:
        warnings.add("NONCRITICAL_CONFLICT")

    if god_score >= approval_threshold and not warnings:
        decision = "APPROVE"
    elif god_score >= caution_threshold:
        decision = "APPROVE_WITH_CAUTION"
    else:
        decision = "REVIEW_REQUIRED"

    return GodActivationResult(
        decision=decision,
        god_score=god_score,
        confidence_ceiling=confidence_ceiling,
        reason_codes=(),
        warnings=tuple(sorted(warnings)),
    )
