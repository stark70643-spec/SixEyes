"""Architecture-stage Trade PnL math tests."""

from decimal import Decimal

from app.services.trade_math import (
    FillValue,
    adverse_entry_slippage,
    estimated_net_liquidation_pnl,
    realized_gross_pnl,
    realized_net_pnl,
    total_recorded_costs,
    unrealized_gross_pnl,
    weighted_average,
)


def test_weighted_average_entry() -> None:
    result = weighted_average([
        FillValue(quantity=1, price=Decimal("100")),
        FillValue(quantity=3, price=Decimal("102")),
    ])
    assert result == Decimal("101.5")


def test_long_realized_pnl() -> None:
    result = realized_gross_pnl(
        direction="LONG",
        average_entry=Decimal("100"),
        exit_price=Decimal("110"),
        exit_quantity=2,
        point_value=Decimal("20"),
    )
    assert result == Decimal("400")


def test_short_realized_pnl() -> None:
    result = realized_gross_pnl(
        direction="SHORT",
        average_entry=Decimal("110"),
        exit_price=Decimal("100"),
        exit_quantity=2,
        point_value=Decimal("20"),
    )
    assert result == Decimal("400")


def test_unrealized_pnl() -> None:
    result = unrealized_gross_pnl(
        direction="LONG",
        average_entry=Decimal("100"),
        mark_price=Decimal("105"),
        open_quantity=2,
        point_value=Decimal("20"),
    )
    assert result == Decimal("200")


def test_costs_and_net() -> None:
    costs = total_recorded_costs(
        commissions=Decimal("4"),
        exchange_fees=Decimal("2"),
        clearing_fees=Decimal("1"),
        platform_fees=Decimal("0"),
        other_fees=Decimal("0"),
    )
    assert costs == Decimal("7")
    assert realized_net_pnl(
        realized_gross=Decimal("100"),
        realized_costs=costs,
    ) == Decimal("93")


def test_estimated_net_liquidation() -> None:
    assert estimated_net_liquidation_pnl(
        realized_gross=Decimal("100"),
        unrealized_gross=Decimal("50"),
        all_recorded_costs=Decimal("10"),
        estimated_future_exit_costs=Decimal("5"),
    ) == Decimal("135")


def test_adverse_entry_slippage_long() -> None:
    assert adverse_entry_slippage(
        direction="LONG",
        reference_entry=Decimal("100"),
        actual_entry=Decimal("101"),
        point_value=Decimal("20"),
        quantity=2,
    ) == Decimal("40")
