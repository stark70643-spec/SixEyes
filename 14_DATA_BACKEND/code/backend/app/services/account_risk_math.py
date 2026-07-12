"""Deterministic account-risk and position-sizing helpers.

Architecture-stage implementation.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_FLOOR
from typing import Iterable


@dataclass(frozen=True)
class InstrumentEconomics:
    tick_size: Decimal
    point_value: Decimal


@dataclass(frozen=True)
class MonetaryBudget:
    name: str
    amount: Decimal
    reserve: Decimal = Decimal("0")
    applicable: bool = True
    verified: bool = True


@dataclass(frozen=True)
class ContractCap:
    name: str
    contracts: int
    applicable: bool = True
    verified: bool = True


@dataclass(frozen=True)
class SizingResult:
    maximum_contracts: int
    binding_constraints: tuple[str, ...]
    blocked_reasons: tuple[str, ...]


def _require_tick_alignment(
    value: Decimal,
    tick_size: Decimal,
    tolerance: Decimal = Decimal("0.000001"),
) -> None:
    if tick_size <= 0:
        raise ValueError("tick_size must be positive")
    raw_ticks = value / tick_size
    integral = raw_ticks.quantize(Decimal("1"))
    if abs(raw_ticks - integral) > tolerance:
        raise ValueError(f"{value} is not aligned to tick size {tick_size}")


def market_risk_per_contract(
    *,
    direction: str,
    entry_price: Decimal,
    stop_price: Decimal,
    economics: InstrumentEconomics,
) -> Decimal:
    direction_upper = direction.upper()
    if direction_upper == "LONG":
        distance = entry_price - stop_price
    elif direction_upper == "SHORT":
        distance = stop_price - entry_price
    else:
        raise ValueError("direction must be LONG or SHORT")
    if distance <= 0:
        raise ValueError("stop must create positive risk")
    _require_tick_alignment(distance, economics.tick_size)
    return distance * economics.point_value


def reward_to_risk(
    *,
    direction: str,
    entry_price: Decimal,
    stop_price: Decimal,
    target_price: Decimal,
) -> Decimal:
    direction_upper = direction.upper()
    if direction_upper == "LONG":
        risk = entry_price - stop_price
        reward = target_price - entry_price
    elif direction_upper == "SHORT":
        risk = stop_price - entry_price
        reward = entry_price - target_price
    else:
        raise ValueError("direction must be LONG or SHORT")
    if risk <= 0:
        raise ValueError("risk must be positive")
    if reward < 0:
        raise ValueError("target must be in the reward direction")
    return reward / risk


def cost_adjusted_risk(
    *,
    market_risk: Decimal,
    estimated_round_trip_cost: Decimal,
    estimated_stop_slippage_cost: Decimal,
) -> Decimal:
    if market_risk <= 0:
        raise ValueError("market_risk must be positive")
    if estimated_round_trip_cost < 0 or estimated_stop_slippage_cost < 0:
        raise ValueError("costs cannot be negative")
    return market_risk + estimated_round_trip_cost + estimated_stop_slippage_cost


def maximum_contracts(
    *,
    risk_per_contract: Decimal,
    monetary_budgets: Iterable[MonetaryBudget],
    contract_caps: Iterable[ContractCap],
) -> SizingResult:
    if risk_per_contract <= 0:
        raise ValueError("risk_per_contract must be positive")

    candidates: list[tuple[str, int]] = []
    blocked: list[str] = []

    for budget in monetary_budgets:
        if not budget.applicable:
            continue
        if not budget.verified:
            blocked.append(f"UNVERIFIED_BUDGET:{budget.name}")
            continue
        usable = max(Decimal("0"), budget.amount - budget.reserve)
        count = int((usable / risk_per_contract).to_integral_value(rounding=ROUND_FLOOR))
        candidates.append((budget.name, max(0, count)))

    for cap in contract_caps:
        if not cap.applicable:
            continue
        if not cap.verified:
            blocked.append(f"UNVERIFIED_CAP:{cap.name}")
            continue
        if cap.contracts < 0:
            raise ValueError("contract cap cannot be negative")
        candidates.append((cap.name, cap.contracts))

    if blocked:
        return SizingResult(
            maximum_contracts=0,
            binding_constraints=(),
            blocked_reasons=tuple(sorted(blocked)),
        )
    if not candidates:
        return SizingResult(
            maximum_contracts=0,
            binding_constraints=(),
            blocked_reasons=("NO_VERIFIED_CONSTRAINTS",),
        )

    minimum = min(count for _, count in candidates)
    binding = tuple(sorted(name for name, count in candidates if count == minimum))
    reasons = ("NO_SAFE_POSITION_SIZE",) if minimum == 0 else ()
    return SizingResult(
        maximum_contracts=minimum,
        binding_constraints=binding,
        blocked_reasons=reasons,
    )
