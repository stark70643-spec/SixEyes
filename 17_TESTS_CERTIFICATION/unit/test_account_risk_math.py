"""Architecture-stage deterministic risk and sizing tests."""

from decimal import Decimal

import pytest

from app.services.account_risk_math import (
    ContractCap,
    InstrumentEconomics,
    MonetaryBudget,
    cost_adjusted_risk,
    market_risk_per_contract,
    maximum_contracts,
    reward_to_risk,
)


NQ = InstrumentEconomics(
    tick_size=Decimal("0.25"),
    point_value=Decimal("20"),
)


def test_nq_ten_point_risk_is_two_hundred() -> None:
    assert market_risk_per_contract(
        direction="LONG",
        entry_price=Decimal("20000"),
        stop_price=Decimal("19990"),
        economics=NQ,
    ) == Decimal("200")


def test_short_risk() -> None:
    assert market_risk_per_contract(
        direction="SHORT",
        entry_price=Decimal("20000"),
        stop_price=Decimal("20010"),
        economics=NQ,
    ) == Decimal("200")


def test_invalid_stop_direction_rejected() -> None:
    with pytest.raises(ValueError):
        market_risk_per_contract(
            direction="LONG",
            entry_price=Decimal("20000"),
            stop_price=Decimal("20010"),
            economics=NQ,
        )


def test_reward_to_risk() -> None:
    assert reward_to_risk(
        direction="LONG",
        entry_price=Decimal("100"),
        stop_price=Decimal("90"),
        target_price=Decimal("120"),
    ) == Decimal("2")


def test_cost_adjusted_risk() -> None:
    assert cost_adjusted_risk(
        market_risk=Decimal("200"),
        estimated_round_trip_cost=Decimal("5"),
        estimated_stop_slippage_cost=Decimal("10"),
    ) == Decimal("215")


def test_strictest_budget_and_cap_win() -> None:
    result = maximum_contracts(
        risk_per_contract=Decimal("200"),
        monetary_budgets=[
            MonetaryBudget("PER_TRADE", Decimal("1000")),
            MonetaryBudget("DAILY", Decimal("600")),
        ],
        contract_caps=[
            ContractCap("USER_CAP", 2),
            ContractCap("PROVIDER_CAP", 5),
        ],
    )
    assert result.maximum_contracts == 2
    assert "USER_CAP" in result.binding_constraints


def test_unverified_constraint_blocks() -> None:
    result = maximum_contracts(
        risk_per_contract=Decimal("200"),
        monetary_budgets=[
            MonetaryBudget("DAILY", Decimal("1000"), verified=False),
        ],
        contract_caps=[ContractCap("USER_CAP", 2)],
    )
    assert result.maximum_contracts == 0
    assert result.blocked_reasons
