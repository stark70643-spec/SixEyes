"""Unit tests for the Clock interface (offline; pure stdlib)."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta

import pytest

from app.core.clock import Clock, FixedClock, SystemClock

pytestmark = pytest.mark.unit


def test_system_clock_is_timezone_aware_utc() -> None:
    clock: Clock = SystemClock()
    now = clock.now()
    assert now.tzinfo is not None
    assert now.utcoffset() == timedelta(0)


def test_fixed_clock_returns_fixed_instant() -> None:
    instant = datetime(2026, 7, 12, 12, 0, 0, tzinfo=UTC)
    clock = FixedClock(instant)
    assert clock.now() == instant
    assert clock.now() == instant  # does not move on its own


def test_fixed_clock_advance() -> None:
    clock = FixedClock(datetime(2026, 7, 12, tzinfo=UTC))
    clock.advance(timedelta(hours=1, minutes=30))
    assert clock.now() == datetime(2026, 7, 12, 1, 30, tzinfo=UTC)


def test_fixed_clock_rejects_naive_instant() -> None:
    with pytest.raises(ValueError):
        FixedClock(datetime(2026, 7, 12, 12, 0, 0))  # naive


def test_fixed_clock_normalizes_to_utc() -> None:
    from datetime import timezone

    plus_two = timezone(timedelta(hours=2))
    clock = FixedClock(datetime(2026, 7, 12, 14, 0, 0, tzinfo=plus_two))
    assert clock.now() == datetime(2026, 7, 12, 12, 0, 0, tzinfo=UTC)


def test_protocol_isinstance() -> None:
    assert isinstance(SystemClock(), Clock)
    assert isinstance(FixedClock(datetime(2026, 1, 1, tzinfo=UTC)), Clock)
