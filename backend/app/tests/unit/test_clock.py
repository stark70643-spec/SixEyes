"""Unit tests for the Clock interface (offline; pure stdlib).

The examples pin fixed edge cases. The properties at the end pin the invariants
`SIXEYES-DATA-DB-001 §6` actually depends on — every timestamp is timezone-aware UTC,
whatever zone it arrived in — across the whole space of instants and zones, rather than the
single `+02:00` sample an example can reach.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta

import pytest
from hypothesis import given
from hypothesis import strategies as st

from app.core.clock import Clock, FixedClock, SystemClock

pytestmark = pytest.mark.unit

# Instants are bounded to 1900-2200 so that advancing by up to ±100 days cannot overflow
# `datetime`. Every generated instant is timezone-aware and real (no DST-imaginary times),
# so no example is ever filtered away.
_AWARE_INSTANTS = st.datetimes(
    min_value=datetime(1900, 1, 1),
    max_value=datetime(2200, 1, 1),
    timezones=st.timezones(),
    allow_imaginary=False,
)
_DELTAS = st.timedeltas(
    min_value=timedelta(days=-100),
    max_value=timedelta(days=100),
)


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


# --------------------------------------------------------------------------- #
# Properties.
#
# No `assume()` is used: the strategies are bounded so every generated example is a valid
# input, and none are filtered away.
# --------------------------------------------------------------------------- #


@given(instant=_AWARE_INSTANTS)
def test_property_any_timezone_normalizes_to_utc(instant: datetime) -> None:
    """`SIXEYES-DATA-DB-001 §6`: every timestamp is timezone-aware UTC.

    The example test proves this for a single `+02:00` instant. The rule has to hold for
    *any* zone a caller might hand in — including the half-hour and 45-minute offsets that
    trip naive conversion code — or a non-UTC value reaches the database and the whole
    "all timestamps are UTC" guarantee is a comment rather than a fact.
    """
    now = FixedClock(instant).now()

    assert now.tzinfo is not None
    assert now.utcoffset() == timedelta(0)
    assert now.timestamp() == instant.timestamp()  # the same absolute moment, re-expressed


@given(instant=_AWARE_INSTANTS)
def test_property_fixed_clock_does_not_drift(instant: datetime) -> None:
    """A deterministic clock must return the same instant every time it is asked.

    Determinism is the entire purpose of `FixedClock`; a clock that moved on its own would
    make every replay and fixture non-reproducible.
    """
    clock = FixedClock(instant)
    assert clock.now() == clock.now() == clock.now()


@given(instant=_AWARE_INSTANTS, delta=_DELTAS)
def test_property_advance_is_exactly_additive(instant: datetime, delta: timedelta) -> None:
    """`advance(d)` moves the clock by exactly `d` — forwards or backwards, no rounding."""
    clock = FixedClock(instant)
    before = clock.now()
    clock.advance(delta)
    assert clock.now() - before == delta


@given(instant=_AWARE_INSTANTS, first=_DELTAS, second=_DELTAS)
def test_property_advances_accumulate(
    instant: datetime, first: timedelta, second: timedelta
) -> None:
    """Successive advances compose. The clock has no hidden state that resets."""
    clock = FixedClock(instant)
    start = clock.now()
    clock.advance(first)
    clock.advance(second)
    assert clock.now() - start == first + second


@given(instant=_AWARE_INSTANTS, delta=_DELTAS)
def test_property_advanced_clock_stays_utc(instant: datetime, delta: timedelta) -> None:
    """Advancing must not quietly reintroduce a non-UTC offset."""
    clock = FixedClock(instant)
    clock.advance(delta)
    now = clock.now()

    assert now.tzinfo is not None
    assert now.utcoffset() == timedelta(0)
