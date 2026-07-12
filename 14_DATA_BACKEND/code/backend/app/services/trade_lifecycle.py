"""Trade lifecycle and quantity derivation helpers."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


TERMINAL_STATES = {
    "CLOSED",
    "CANCELLED",
    "REJECTED",
    "VOIDED_BY_CORRECTION",
    "ARCHIVED",
}


@dataclass(frozen=True)
class TradeState:
    state: str
    entered_quantity: int
    exited_quantity: int
    open_quantity: int
    version: int
    opened_at: datetime | None = None
    closed_at: datetime | None = None
    close_reason: str | None = None


class InvalidTradeTransition(ValueError):
    pass


def derive_state(
    *,
    entered_quantity: int,
    exited_quantity: int,
) -> str:
    if entered_quantity < 0 or exited_quantity < 0:
        raise ValueError("quantities cannot be negative")
    if exited_quantity > entered_quantity:
        raise ValueError("exited quantity cannot exceed entered quantity")
    open_quantity = entered_quantity - exited_quantity
    if entered_quantity == 0:
        return "CONFIRMED_AWAITING_ENTRY"
    if exited_quantity == 0:
        return "OPEN"
    if open_quantity > 0:
        return "PARTIALLY_CLOSED"
    return "CLOSED"


def apply_entry(
    state: TradeState,
    *,
    quantity: int,
    fill_time: datetime,
    allow_scale_in_after_exit: bool = False,
) -> TradeState:
    if state.state in TERMINAL_STATES:
        raise InvalidTradeTransition("terminal Trade cannot receive entry fill")
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    if state.exited_quantity > 0 and not allow_scale_in_after_exit:
        raise InvalidTradeTransition("scale-in after exit is disabled")
    entered = state.entered_quantity + quantity
    open_quantity = entered - state.exited_quantity
    return TradeState(
        state=derive_state(
            entered_quantity=entered,
            exited_quantity=state.exited_quantity,
        ),
        entered_quantity=entered,
        exited_quantity=state.exited_quantity,
        open_quantity=open_quantity,
        version=state.version + 1,
        opened_at=state.opened_at or fill_time,
    )


def apply_exit(
    state: TradeState,
    *,
    quantity: int,
    fill_time: datetime,
    close_reason: str | None = None,
) -> TradeState:
    if state.state in TERMINAL_STATES:
        raise InvalidTradeTransition("terminal Trade cannot receive exit fill")
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    if quantity > state.open_quantity:
        raise InvalidTradeTransition("exit quantity exceeds open quantity")
    exited = state.exited_quantity + quantity
    open_quantity = state.entered_quantity - exited
    new_state = derive_state(
        entered_quantity=state.entered_quantity,
        exited_quantity=exited,
    )
    return TradeState(
        state=new_state,
        entered_quantity=state.entered_quantity,
        exited_quantity=exited,
        open_quantity=open_quantity,
        version=state.version + 1,
        opened_at=state.opened_at,
        closed_at=fill_time if new_state == "CLOSED" else None,
        close_reason=close_reason if new_state == "CLOSED" else None,
    )
