"""Versioned drawdown template calculations.

Provider Rule Profiles must select and configure an exact algorithm.
"""

from decimal import Decimal


def static_threshold(
    *,
    reference_balance: Decimal,
    maximum_loss_amount: Decimal,
) -> Decimal:
    if maximum_loss_amount < 0:
        raise ValueError("maximum_loss_amount cannot be negative")
    return reference_balance - maximum_loss_amount


def trailing_intraday_equity_threshold(
    *,
    previous_high_water_mark: Decimal,
    current_equity: Decimal,
    trailing_amount: Decimal,
    threshold_floor: Decimal | None = None,
) -> tuple[Decimal, Decimal]:
    if trailing_amount < 0:
        raise ValueError("trailing_amount cannot be negative")
    high_water_mark = max(previous_high_water_mark, current_equity)
    threshold = high_water_mark - trailing_amount
    if threshold_floor is not None:
        threshold = max(threshold, threshold_floor)
    return high_water_mark, threshold


def trailing_realized_balance_threshold(
    *,
    previous_high_water_mark: Decimal,
    realized_balance: Decimal,
    trailing_amount: Decimal,
    threshold_floor: Decimal | None = None,
) -> tuple[Decimal, Decimal]:
    if trailing_amount < 0:
        raise ValueError("trailing_amount cannot be negative")
    high_water_mark = max(previous_high_water_mark, realized_balance)
    threshold = high_water_mark - trailing_amount
    if threshold_floor is not None:
        threshold = max(threshold, threshold_floor)
    return high_water_mark, threshold
