"""Architecture-stage Signal lifecycle tests."""

from datetime import UTC, datetime, timedelta

import pytest

from app.services.signal_lifecycle import (
    InvalidSignalTransition,
    LifecycleState,
    activate,
    consume,
    expire,
    invalidate,
)


def _validating() -> LifecycleState:
    return LifecycleState(
        lifecycle="VALIDATING",
        tradability="NOT_TRADABLE",
        user_action="NONE",
        version=1,
    )


def test_activate() -> None:
    now = datetime.now(UTC)
    state = activate(
        _validating(),
        activated_at=now,
        expires_at=now + timedelta(minutes=5),
    )
    assert state.lifecycle == "ACTIVE"
    assert state.tradability == "TRADABLE"


def test_expiry_disables_tradability() -> None:
    now = datetime.now(UTC)
    active = activate(
        _validating(),
        activated_at=now,
        expires_at=now + timedelta(minutes=5),
    )
    expired = expire(
        active,
        expired_at=now + timedelta(minutes=5),
        reason="TIME_WINDOW_ENDED",
    )
    assert expired.lifecycle == "EXPIRED"
    assert expired.tradability == "NOT_TRADABLE"


def test_consume_requires_active_tradable() -> None:
    with pytest.raises(InvalidSignalTransition):
        consume(
            _validating(),
            consumed_at=datetime.now(UTC),
            trade_id="TRD-1",
        )


def test_consumed_signal_can_later_expire_without_closing_trade() -> None:
    now = datetime.now(UTC)
    active = activate(
        _validating(),
        activated_at=now,
        expires_at=now + timedelta(minutes=5),
    )
    consumed = consume(
        active,
        consumed_at=now + timedelta(minutes=1),
        trade_id="TRD-1",
    )
    expired = expire(
        consumed,
        expired_at=now + timedelta(minutes=5),
        reason="TIME_WINDOW_ENDED",
    )
    assert expired.trade_id == "TRD-1"
    assert expired.lifecycle == "EXPIRED"


def test_invalidation_is_distinct_from_expiry() -> None:
    now = datetime.now(UTC)
    active = activate(
        _validating(),
        activated_at=now,
        expires_at=now + timedelta(minutes=5),
    )
    invalid = invalidate(
        active,
        invalidated_at=now + timedelta(minutes=1),
        reason="STRUCTURAL_LEVEL_BROKEN",
    )
    assert invalid.lifecycle == "INVALIDATED"
    assert invalid.expiry_reason is None
