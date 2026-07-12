"""Architecture-stage Runtime Control tests."""

from app.services.runtime_control import (
    ScopedState,
    can_release,
    effective_state,
    new_work_permitted,
)


def test_most_restrictive_state_wins() -> None:
    result = effective_state([
        ScopedState("GLOBAL", "ALL", "HEALTHY"),
        ScopedState("MARKET", "NQ", "DEGRADED"),
        ScopedState("PROVIDER", "P-1", "HALTED"),
    ])
    assert result == "HALTED"


def test_degraded_permits_declared_new_work() -> None:
    assert new_work_permitted("DEGRADED") is True
    assert new_work_permitted("PAUSED") is False


def test_release_requires_checks_and_approval() -> None:
    assert can_release(
        active_state="HALTED",
        recovery_checks_passed=True,
        approvals_complete=True,
        conflicting_directive=False,
    )
    assert not can_release(
        active_state="HALTED",
        recovery_checks_passed=False,
        approvals_complete=True,
        conflicting_directive=False,
    )
