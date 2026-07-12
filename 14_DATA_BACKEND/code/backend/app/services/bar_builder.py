"""Deterministic trade-bar builder.

Architecture-stage implementation.
"""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass(frozen=True)
class TradeEvent:
    event_time: datetime
    price: Decimal
    quantity: int


@dataclass(frozen=True)
class TradeBar:
    start_time: datetime
    end_time: datetime
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    volume: int
    trade_count: int


def build_trade_bar(
    *,
    start_time: datetime,
    end_time: datetime,
    trades: list[TradeEvent],
) -> TradeBar | None:
    if end_time <= start_time:
        raise ValueError("end_time must be after start_time")

    in_window = [
        trade for trade in trades
        if start_time <= trade.event_time < end_time
    ]
    if not in_window:
        return None

    ordered = sorted(in_window, key=lambda event: event.event_time)
    if any(event.quantity <= 0 for event in ordered):
        raise ValueError("trade quantity must be positive")

    prices = [event.price for event in ordered]
    return TradeBar(
        start_time=start_time,
        end_time=end_time,
        open=prices[0],
        high=max(prices),
        low=min(prices),
        close=prices[-1],
        volume=sum(event.quantity for event in ordered),
        trade_count=len(ordered),
    )
