"""Architecture-stage Trade lifecycle tests."""

from datetime import UTC, datetime

import pytest

from app.services.trade_lifecycle import (
    InvalidTradeTransition,
    TradeState,
    apply_entry,
    apply_exit,
    derive_state,
)


def _awaiting() -> TradeState:
    return TradeState(
        state="CONFIRMED_AWAITING_ENTRY",
        entered_quantity=0,
        exited_quantity=0,
        open_quantity=0,
        version=1,
    )


def test_entry_opens_trade() -> None:
    state = apply_entry(
        _awaiting(),
        quantity=2,
        fill_time=datetime.now(UTC),
    )
    assert state.state == "OPEN"
    assert state.open_quantity == 2


def test_partial_exit() -> None:
    opened = apply_entry(
        _awaiting(),
        quantity=2,
        fill_time=datetime.now(UTC),
    )
    partial = apply_exit(
        opened,
        quantity=1,
        fill_time=datetime.now(UTC),
    )
    assert partial.state == "PARTIALLY_CLOSED"
    assert partial.open_quantity == 1


def test_final_exit_closes() -> None:
    opened = apply_entry(
        _awaiting(),
        quantity=2,
        fill_time=datetime.now(UTC),
    )
    closed = apply_exit(
        opened,
        quantity=2,
        fill_time=datetime.now(UTC),
        close_reason="TP2",
    )
    assert closed.state == "CLOSED"
    assert closed.open_quantity == 0
    assert closed.closed_at is not None


def test_exit_over_open_rejected() -> None:
    opened = apply_entry(
        _awaiting(),
        quantity=1,
        fill_time=datetime.now(UTC),
    )
    with pytest.raises(InvalidTradeTransition):
        apply_exit(
            opened,
            quantity=2,
            fill_time=datetime.now(UTC),
        )


def test_scale_in_after_exit_blocked() -> None:
    opened = apply_entry(
        _awaiting(),
        quantity=2,
        fill_time=datetime.now(UTC),
    )
    partial = apply_exit(
        opened,
        quantity=1,
        fill_time=datetime.now(UTC),
    )
    with pytest.raises(InvalidTradeTransition):
        apply_entry(
            partial,
            quantity=1,
            fill_time=datetime.now(UTC),
        )


def test_derive_state() -> None:
    assert derive_state(entered_quantity=0, exited_quantity=0) == "CONFIRMED_AWAITING_ENTRY"
    assert derive_state(entered_quantity=2, exited_quantity=0) == "OPEN"
    assert derive_state(entered_quantity=2, exited_quantity=1) == "PARTIALLY_CLOSED"
    assert derive_state(entered_quantity=2, exited_quantity=2) == "CLOSED"
