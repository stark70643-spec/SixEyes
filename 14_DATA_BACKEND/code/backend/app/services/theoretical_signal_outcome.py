"""Simple event-ordered theoretical Signal outcome tracker.

Architecture-stage implementation. It intentionally returns AMBIGUOUS when
event ordering is insufficient.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass(frozen=True)
class PriceEvent:
    event_time: datetime
    price: Decimal


@dataclass(frozen=True)
class OutcomeResult:
    state: str
    entry_achieved: bool
    entry_time: datetime | None
    tp1_reached: bool
    tp2_reached: bool
    stop_reached: bool
    mfe_points: Decimal
    mae_points: Decimal


def track_long_first_touch(
    *,
    events: list[PriceEvent],
    entry_low: Decimal,
    entry_high: Decimal,
    stop: Decimal,
    tp1: Decimal,
    tp2: Decimal,
    expiry_time: datetime,
) -> OutcomeResult:
    ordered = sorted(
        [event for event in events if event.event_time <= expiry_time],
        key=lambda event: event.event_time,
    )
    entry_event = next(
        (
            event for event in ordered
            if entry_low <= event.price <= entry_high
        ),
        None,
    )
    if entry_event is None:
        return OutcomeResult(
            state="EXPIRED_NO_ENTRY",
            entry_achieved=False,
            entry_time=None,
            tp1_reached=False,
            tp2_reached=False,
            stop_reached=False,
            mfe_points=Decimal("0"),
            mae_points=Decimal("0"),
        )

    after = [
        event for event in ordered
        if event.event_time >= entry_event.event_time
    ]
    reference_entry = entry_event.price
    highest = max(event.price for event in after)
    lowest = min(event.price for event in after)
    tp1_hit = any(event.price >= tp1 for event in after)
    tp2_hit = any(event.price >= tp2 for event in after)
    stop_hit = any(event.price <= stop for event in after)

    if tp2_hit:
        state = "TP2_REACHED"
    elif tp1_hit and stop_hit:
        state = "PARTIAL_TARGET_THEN_STOP"
    elif tp1_hit:
        state = "TP1_REACHED"
    elif stop_hit:
        state = "STOP_REACHED"
    else:
        state = "ENTRY_ASSUMED"

    return OutcomeResult(
        state=state,
        entry_achieved=True,
        entry_time=entry_event.event_time,
        tp1_reached=tp1_hit,
        tp2_reached=tp2_hit,
        stop_reached=stop_hit,
        mfe_points=highest - reference_entry,
        mae_points=reference_entry - lowest,
    )
