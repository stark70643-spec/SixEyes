"""Conservative Signal activation-gate evaluation."""

from __future__ import annotations

from dataclasses import dataclass


PASS_STATES = {"PASS"}
CAUTION_STATES = {"PASS_WITH_CAUTION"}


@dataclass(frozen=True)
class GateInput:
    gate_id: str
    state: str
    hard: bool
    reason_codes: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()


@dataclass(frozen=True)
class ActivationResult:
    final_decision: str
    reason_codes: tuple[str, ...]
    warnings: tuple[str, ...]


def evaluate_activation(gates: list[GateInput]) -> ActivationResult:
    if not gates:
        return ActivationResult(
            final_decision="REVIEW_REQUIRED",
            reason_codes=("NO_GATES",),
            warnings=(),
        )

    hard_nonpass = [
        gate for gate in gates
        if gate.hard and gate.state not in PASS_STATES
    ]
    if hard_nonpass:
        states = {gate.state for gate in hard_nonpass}
        if "BLOCK" in states or "STALE" in states or "UNAVAILABLE" in states:
            decision = "BLOCK"
        else:
            decision = "REVIEW_REQUIRED"
        return ActivationResult(
            final_decision=decision,
            reason_codes=tuple(sorted({
                reason
                for gate in hard_nonpass
                for reason in gate.reason_codes
            })),
            warnings=tuple(sorted({
                warning for gate in gates for warning in gate.warnings
            })),
        )

    advisory_nonpass = [
        gate for gate in gates
        if not gate.hard and gate.state not in PASS_STATES
    ]
    warnings = tuple(sorted({
        warning for gate in gates for warning in gate.warnings
    }))
    reasons = tuple(sorted({
        reason
        for gate in advisory_nonpass
        for reason in gate.reason_codes
    }))

    if advisory_nonpass or warnings:
        return ActivationResult(
            final_decision="ACTIVATE_WITH_CAUTION",
            reason_codes=reasons,
            warnings=warnings,
        )

    return ActivationResult(
        final_decision="ACTIVATE",
        reason_codes=(),
        warnings=(),
    )
