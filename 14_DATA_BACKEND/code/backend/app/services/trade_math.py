"""Deterministic weighted-average Trade math.

Architecture-stage implementation.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Iterable


@dataclass(frozen=True)
class FillValue:
    quantity: int
    price: Decimal


@dataclass(frozen=True)
class ExitLegResult:
    quantity: int
    price: Decimal
    gross_pnl: Decimal


def weighted_average(fills: Iterable[FillValue]) -> Decimal | None:
    items = list(fills)
    if not items:
        return None
    if any(item.quantity <= 0 for item in items):
        raise ValueError("fill quantities must be positive")
    total_quantity = sum(item.quantity for item in items)
    numerator = sum(
        item.price * Decimal(item.quantity)
        for item in items
    )
    return numerator / Decimal(total_quantity)


def realized_gross_pnl(
    *,
    direction: str,
    average_entry: Decimal,
    exit_price: Decimal,
    exit_quantity: int,
    point_value: Decimal,
) -> Decimal:
    if exit_quantity <= 0:
        raise ValueError("exit quantity must be positive")
    if point_value <= 0:
        raise ValueError("point value must be positive")
    direction_upper = direction.upper()
    if direction_upper == "LONG":
        distance = exit_price - average_entry
    elif direction_upper == "SHORT":
        distance = average_entry - exit_price
    else:
        raise ValueError("direction must be LONG or SHORT")
    return distance * point_value * Decimal(exit_quantity)


def unrealized_gross_pnl(
    *,
    direction: str,
    average_entry: Decimal,
    mark_price: Decimal,
    open_quantity: int,
    point_value: Decimal,
) -> Decimal:
    if open_quantity < 0:
        raise ValueError("open quantity cannot be negative")
    if point_value <= 0:
        raise ValueError("point value must be positive")
    direction_upper = direction.upper()
    if direction_upper == "LONG":
        distance = mark_price - average_entry
    elif direction_upper == "SHORT":
        distance = average_entry - mark_price
    else:
        raise ValueError("direction must be LONG or SHORT")
    return distance * point_value * Decimal(open_quantity)


def total_recorded_costs(
    *,
    commissions: Decimal,
    exchange_fees: Decimal,
    clearing_fees: Decimal,
    platform_fees: Decimal,
    other_fees: Decimal,
) -> Decimal:
    values = (
        commissions,
        exchange_fees,
        clearing_fees,
        platform_fees,
        other_fees,
    )
    if any(value < 0 for value in values):
        raise ValueError("costs cannot be negative")
    return sum(values, Decimal("0"))


def realized_net_pnl(
    *,
    realized_gross: Decimal,
    realized_costs: Decimal,
) -> Decimal:
    if realized_costs < 0:
        raise ValueError("realized costs cannot be negative")
    return realized_gross - realized_costs


def estimated_net_liquidation_pnl(
    *,
    realized_gross: Decimal,
    unrealized_gross: Decimal,
    all_recorded_costs: Decimal,
    estimated_future_exit_costs: Decimal,
) -> Decimal:
    if all_recorded_costs < 0 or estimated_future_exit_costs < 0:
        raise ValueError("costs cannot be negative")
    return (
        realized_gross
        + unrealized_gross
        - all_recorded_costs
        - estimated_future_exit_costs
    )


def adverse_entry_slippage(
    *,
    direction: str,
    reference_entry: Decimal,
    actual_entry: Decimal,
    point_value: Decimal,
    quantity: int,
) -> Decimal:
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    direction_upper = direction.upper()
    if direction_upper == "LONG":
        adverse_distance = max(Decimal("0"), actual_entry - reference_entry)
    elif direction_upper == "SHORT":
        adverse_distance = max(Decimal("0"), reference_entry - actual_entry)
    else:
        raise ValueError("direction must be LONG or SHORT")
    return adverse_distance * point_value * Decimal(quantity)
