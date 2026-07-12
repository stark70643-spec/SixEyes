"""Architecture-stage Trade Management contract tests."""

from datetime import UTC, datetime
from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.schemas.trade_management_contracts import (
    FillSource,
    FillType,
    TradeFill,
    TradeLifecycleSnapshot,
    TradeState,
)


def test_exit_fill_requires_reason() -> None:
    with pytest.raises(ValidationError):
        TradeFill(
            fill_id="F-1",
            trade_id="T-1",
            fill_type=FillType.EXIT,
            quantity=1,
            price=Decimal("100"),
            fill_time=datetime.now(UTC),
            source=FillSource.MANUAL,
            idempotency_key="K-1",
            created_at=datetime.now(UTC),
        )


def test_closed_requires_zero_open_quantity() -> None:
    with pytest.raises(ValidationError):
        TradeLifecycleSnapshot(
            trade_id="T-1",
            state=TradeState.CLOSED,
            version=1,
            entered_quantity=2,
            exited_quantity=1,
            open_quantity=1,
            closed_at=datetime.now(UTC),
            updated_at=datetime.now(UTC),
        )


def test_partial_state_valid() -> None:
    snapshot = TradeLifecycleSnapshot(
        trade_id="T-1",
        state=TradeState.PARTIALLY_CLOSED,
        version=2,
        entered_quantity=2,
        exited_quantity=1,
        open_quantity=1,
        updated_at=datetime.now(UTC),
    )
    assert snapshot.open_quantity == 1
