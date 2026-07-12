"""Architecture-stage drawdown template tests."""

from decimal import Decimal

from app.services.drawdown_engine import (
    static_threshold,
    trailing_intraday_equity_threshold,
    trailing_realized_balance_threshold,
)


def test_static_threshold() -> None:
    assert static_threshold(
        reference_balance=Decimal("50000"),
        maximum_loss_amount=Decimal("2000"),
    ) == Decimal("48000")


def test_intraday_trailing_updates_high_water_mark() -> None:
    high, threshold = trailing_intraday_equity_threshold(
        previous_high_water_mark=Decimal("50000"),
        current_equity=Decimal("51000"),
        trailing_amount=Decimal("2000"),
    )
    assert high == Decimal("51000")
    assert threshold == Decimal("49000")


def test_floor_prevents_threshold_falling_below_floor() -> None:
    high, threshold = trailing_realized_balance_threshold(
        previous_high_water_mark=Decimal("50000"),
        realized_balance=Decimal("49000"),
        trailing_amount=Decimal("3000"),
        threshold_floor=Decimal("48000"),
    )
    assert high == Decimal("50000")
    assert threshold == Decimal("48000")
