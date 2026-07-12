"""Instrument-aware deterministic math.

Architecture-stage implementation suitable for unit testing.
"""

from decimal import Decimal, ROUND_HALF_UP

from app.schemas.market_data_contracts import InstrumentSpec


class PriceAlignmentError(ValueError):
    """Raised when a price or distance is not aligned to the instrument tick."""


def tick_count(
    price_distance: Decimal,
    spec: InstrumentSpec,
    *,
    tolerance: Decimal = Decimal("0.000001"),
) -> int:
    raw = price_distance / spec.minimum_price_increment
    rounded = raw.quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    if abs(raw - rounded) > tolerance:
        raise PriceAlignmentError(
            f"{price_distance} is not aligned to tick size "
            f"{spec.minimum_price_increment}"
        )
    return int(rounded)


def money_value(
    price_distance: Decimal,
    quantity: int,
    spec: InstrumentSpec,
) -> Decimal:
    if quantity < 0:
        raise ValueError("quantity cannot be negative")
    return price_distance * spec.point_value * Decimal(quantity)


def gross_pnl(
    *,
    direction: str,
    entry_price: Decimal,
    exit_price: Decimal,
    quantity: int,
    spec: InstrumentSpec,
) -> Decimal:
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    direction_upper = direction.upper()
    if direction_upper == "LONG":
        distance = exit_price - entry_price
    elif direction_upper == "SHORT":
        distance = entry_price - exit_price
    else:
        raise ValueError("direction must be LONG or SHORT")
    tick_count(distance, spec)
    return money_value(distance, quantity, spec)


def net_pnl(
    gross: Decimal,
    *,
    commissions: Decimal = Decimal("0"),
    exchange_fees: Decimal = Decimal("0"),
    slippage_cost: Decimal = Decimal("0"),
) -> Decimal:
    for value in (commissions, exchange_fees, slippage_cost):
        if value < 0:
            raise ValueError("costs cannot be negative")
    return gross - commissions - exchange_fees - slippage_cost
