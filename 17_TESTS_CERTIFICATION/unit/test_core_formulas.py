"""Architecture-stage core-formula tests."""

from decimal import Decimal

import pytest

from app.services.core_formulas import (
    quote_midpoint,
    simple_return,
    top_of_book_imbalance,
    typical_price,
    vwap,
)


def test_typical_price() -> None:
    assert typical_price(
        Decimal("12"), Decimal("9"), Decimal("9")
    ) == Decimal("10")


def test_vwap() -> None:
    assert vwap(
        [Decimal("100"), Decimal("102")],
        [1, 3],
    ) == Decimal("101.5")


def test_vwap_zero_quantity_is_unknown() -> None:
    assert vwap([Decimal("100")], [0]) is None


def test_simple_return() -> None:
    assert simple_return(Decimal("110"), Decimal("100")) == Decimal("0.1")


def test_midpoint_rejects_crossed_quote() -> None:
    with pytest.raises(ValueError):
        quote_midpoint(Decimal("101"), Decimal("100"))


def test_imbalance_range_example() -> None:
    assert top_of_book_imbalance(
        Decimal("75"), Decimal("25")
    ) == Decimal("0.5")
