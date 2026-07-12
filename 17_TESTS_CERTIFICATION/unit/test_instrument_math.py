"""Architecture-stage instrument-math tests."""

from datetime import UTC, date, datetime
from decimal import Decimal

import pytest

from app.schemas.market_data_contracts import InstrumentSpec, VerificationStatus
from app.services.instrument_math import (
    PriceAlignmentError,
    gross_pnl,
    money_value,
    net_pnl,
    tick_count,
)


def _nq() -> InstrumentSpec:
    return InstrumentSpec(
        instrument_id="INST-NQ",
        root_symbol="NQ",
        display_name="E-mini Nasdaq-100 Futures",
        exchange="CME",
        quote_unit="INDEX_POINT",
        contract_unit=Decimal("1"),
        contract_multiplier=Decimal("20"),
        minimum_price_increment=Decimal("0.25"),
        tick_value=Decimal("5"),
        point_value=Decimal("20"),
        price_decimal_places=2,
        settlement_type="CASH",
        calendar_id="CAL-CME-NQ",
        roll_policy_id="ROLL-NQ",
        active=True,
        effective_from=date(2026, 7, 11),
        specification_version="v1",
        verification_status=VerificationStatus.VERIFIED,
        verified_at=datetime.now(UTC),
        source_references=["CME"],
    )


def _gc() -> InstrumentSpec:
    return InstrumentSpec(
        instrument_id="INST-GC",
        root_symbol="GC",
        display_name="COMEX Gold Futures",
        exchange="COMEX",
        quote_unit="USD_PER_TROY_OUNCE",
        contract_unit=Decimal("100"),
        contract_multiplier=Decimal("100"),
        minimum_price_increment=Decimal("0.10"),
        tick_value=Decimal("10"),
        point_value=Decimal("100"),
        price_decimal_places=2,
        settlement_type="DELIVERABLE",
        calendar_id="CAL-COMEX-GC",
        roll_policy_id="ROLL-GC",
        active=True,
        effective_from=date(2026, 7, 11),
        specification_version="v1",
        verification_status=VerificationStatus.VERIFIED,
        verified_at=datetime.now(UTC),
        source_references=["CME", "COMEX Rulebook"],
    )


def test_nq_tick_value_identity() -> None:
    spec = _nq()
    assert spec.minimum_price_increment * spec.point_value == spec.tick_value


def test_gc_tick_value_identity() -> None:
    spec = _gc()
    assert spec.minimum_price_increment * spec.point_value == spec.tick_value


def test_nq_one_tick_is_five_dollars() -> None:
    assert money_value(Decimal("0.25"), 1, _nq()) == Decimal("5.00")


def test_gc_one_tick_is_ten_dollars() -> None:
    assert money_value(Decimal("0.10"), 1, _gc()) == Decimal("10.00")


def test_nq_ten_points_is_two_hundred_dollars() -> None:
    assert money_value(Decimal("10"), 1, _nq()) == Decimal("200")


def test_gc_five_dollars_is_five_hundred_dollars() -> None:
    assert money_value(Decimal("5"), 1, _gc()) == Decimal("500")


def test_misaligned_price_distance_is_rejected() -> None:
    with pytest.raises(PriceAlignmentError):
        tick_count(Decimal("0.10"), _nq())


def test_long_and_short_pnl() -> None:
    spec = _nq()
    assert gross_pnl(
        direction="LONG",
        entry_price=Decimal("20000"),
        exit_price=Decimal("20010"),
        quantity=1,
        spec=spec,
    ) == Decimal("200")
    assert gross_pnl(
        direction="SHORT",
        entry_price=Decimal("20010"),
        exit_price=Decimal("20000"),
        quantity=1,
        spec=spec,
    ) == Decimal("200")


def test_net_pnl_subtracts_costs() -> None:
    assert net_pnl(
        Decimal("200"),
        commissions=Decimal("4"),
        exchange_fees=Decimal("2"),
        slippage_cost=Decimal("5"),
    ) == Decimal("189")
