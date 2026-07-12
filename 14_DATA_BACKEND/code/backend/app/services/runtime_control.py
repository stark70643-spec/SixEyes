"""Runtime-control state and directive helpers."""

from __future__ import annotations

from dataclasses import dataclass


RESTRICTIVENESS = {
    "HEALTHY": 0,
    "DEGRADED": 1,
    "PAUSED": 2,
    "BLOCKED": 3,
    "HALTED": 4,
    "QUARANTINED": 5,
    "FROZEN": 6,
    "UNKNOWN": 5,
}


@dataclass(frozen=True)
class ScopedState:
    scope_type: str
    scope_id: str
    state: str


def effective_state(states: list[ScopedState]) -> str:
    if not states:
        return "UNKNOWN"
    unknown = [
        state.state for state in states
        if state.state not in RESTRICTIVENESS
    ]
    if unknown:
        raise ValueError(f"unknown runtime states: {unknown}")
    return max(
        states,
        key=lambda item: RESTRICTIVENESS[item.state],
    ).state


def new_work_permitted(state: str) -> bool:
    if state not in RESTRICTIVENESS:
        raise ValueError("unknown runtime state")
    return state in {"HEALTHY", "DEGRADED"}


def can_release(
    *,
    active_state: str,
    recovery_checks_passed: bool,
    approvals_complete: bool,
    conflicting_directive: bool,
) -> bool:
    if active_state == "HEALTHY":
        return True
    return (
        recovery_checks_passed
        and approvals_complete
        and not conflicting_directive
    )
