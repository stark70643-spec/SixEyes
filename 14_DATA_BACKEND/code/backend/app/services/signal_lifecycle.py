"""Deterministic Signal lifecycle transition rules."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class LifecycleState:
    lifecycle: str
    tradability: str
    user_action: str
    version: int
    activated_at: datetime | None = None
    expires_at: datetime | None = None
    expired_at: datetime | None = None
    expiry_reason: str | None = None
    invalidated_at: datetime | None = None
    invalidation_reason: str | None = None
    consumed_at: datetime | None = None
    trade_id: str | None = None


class InvalidSignalTransition(ValueError):
    pass


def activate(
    state: LifecycleState,
    *,
    activated_at: datetime,
    expires_at: datetime,
) -> LifecycleState:
    if state.lifecycle != "VALIDATING" or state.tradability != "NOT_TRADABLE":
        raise InvalidSignalTransition("only VALIDATING Signal may activate")
    if expires_at <= activated_at:
        raise InvalidSignalTransition("expiry must follow activation")
    return LifecycleState(
        lifecycle="ACTIVE",
        tradability="TRADABLE",
        user_action="NONE",
        version=state.version + 1,
        activated_at=activated_at,
        expires_at=expires_at,
    )


def expire(
    state: LifecycleState,
    *,
    expired_at: datetime,
    reason: str,
) -> LifecycleState:
    if state.lifecycle != "ACTIVE":
        raise InvalidSignalTransition("only ACTIVE Signal may expire")
    if not reason:
        raise InvalidSignalTransition("expiry reason is required")
    return LifecycleState(
        lifecycle="EXPIRED",
        tradability="NOT_TRADABLE",
        user_action=state.user_action,
        version=state.version + 1,
        activated_at=state.activated_at,
        expires_at=state.expires_at,
        expired_at=expired_at,
        expiry_reason=reason,
        consumed_at=state.consumed_at,
        trade_id=state.trade_id,
    )


def invalidate(
    state: LifecycleState,
    *,
    invalidated_at: datetime,
    reason: str,
) -> LifecycleState:
    if state.lifecycle != "ACTIVE":
        raise InvalidSignalTransition("only ACTIVE Signal may invalidate")
    if not reason:
        raise InvalidSignalTransition("invalidation reason is required")
    return LifecycleState(
        lifecycle="INVALIDATED",
        tradability="NOT_TRADABLE",
        user_action=state.user_action,
        version=state.version + 1,
        activated_at=state.activated_at,
        expires_at=state.expires_at,
        invalidated_at=invalidated_at,
        invalidation_reason=reason,
        consumed_at=state.consumed_at,
        trade_id=state.trade_id,
    )


def consume(
    state: LifecycleState,
    *,
    consumed_at: datetime,
    trade_id: str,
) -> LifecycleState:
    if state.lifecycle != "ACTIVE" or state.tradability != "TRADABLE":
        raise InvalidSignalTransition("only ACTIVE + TRADABLE Signal may consume")
    if not trade_id:
        raise InvalidSignalTransition("Trade ID is required")
    return LifecycleState(
        lifecycle="ACTIVE",
        tradability="CONSUMED",
        user_action="TAKEN",
        version=state.version + 1,
        activated_at=state.activated_at,
        expires_at=state.expires_at,
        consumed_at=consumed_at,
        trade_id=trade_id,
    )


def watch(state: LifecycleState) -> LifecycleState:
    if state.lifecycle not in {"ACTIVE", "EXPIRED", "INVALIDATED"}:
        raise InvalidSignalTransition("Signal cannot be watched in current lifecycle")
    if state.user_action == "TAKEN":
        raise InvalidSignalTransition("taken Signal cannot become WATCHING")
    return LifecycleState(
        **{
            **state.__dict__,
            "user_action": "WATCHING",
            "version": state.version + 1,
        }
    )


def ignore(state: LifecycleState) -> LifecycleState:
    if state.user_action == "TAKEN":
        raise InvalidSignalTransition("taken Signal cannot become IGNORED")
    return LifecycleState(
        **{
            **state.__dict__,
            "user_action": "IGNORED",
            "version": state.version + 1,
        }
    )
