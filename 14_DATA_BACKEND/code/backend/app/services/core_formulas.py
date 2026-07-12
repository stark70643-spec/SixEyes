"""Core deterministic feature formulas.

Architecture-stage implementation.
"""

from decimal import Decimal
from math import log, sqrt


def typical_price(high: Decimal, low: Decimal, close: Decimal) -> Decimal:
    return (high + low + close) / Decimal("3")


def vwap(prices: list[Decimal], quantities: list[int]) -> Decimal | None:
    if len(prices) != len(quantities):
        raise ValueError("prices and quantities must have equal length")
    if any(quantity < 0 for quantity in quantities):
        raise ValueError("quantities cannot be negative")
    total_quantity = sum(quantities)
    if total_quantity == 0:
        return None
    numerator = sum(
        price * Decimal(quantity)
        for price, quantity in zip(prices, quantities, strict=True)
    )
    return numerator / Decimal(total_quantity)


def simple_return(current: Decimal, previous: Decimal) -> Decimal:
    if previous == 0:
        raise ValueError("previous price cannot be zero")
    return current / previous - Decimal("1")


def log_return(current: float, previous: float) -> float:
    if current <= 0 or previous <= 0:
        raise ValueError("prices must be positive")
    return log(current / previous)


def quote_midpoint(bid: Decimal, ask: Decimal) -> Decimal:
    if ask < bid:
        raise ValueError("ask cannot be below bid")
    return (bid + ask) / Decimal("2")


def top_of_book_imbalance(
    bid_size: Decimal,
    ask_size: Decimal,
) -> Decimal | None:
    if bid_size < 0 or ask_size < 0:
        raise ValueError("sizes cannot be negative")
    denominator = bid_size + ask_size
    if denominator == 0:
        return None
    return (bid_size - ask_size) / denominator


def realized_volatility(
    returns: list[float],
    *,
    sample: bool = False,
) -> float | None:
    count = len(returns)
    minimum = 2 if sample else 1
    if count < minimum:
        return None
    mean = sum(returns) / count
    denominator = count - 1 if sample else count
    variance = sum((value - mean) ** 2 for value in returns) / denominator
    return sqrt(variance)
