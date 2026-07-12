"""Architecture-stage Black-76 tests."""

from math import isclose

import pytest

from app.services.black76 import black76


def test_call_put_parity_for_futures_options() -> None:
    call = black76(
        option_type="CALL",
        futures_price=100.0,
        strike=95.0,
        time_to_expiry_years=0.5,
        volatility_decimal=0.20,
        continuously_compounded_rate=0.04,
    )
    put = black76(
        option_type="PUT",
        futures_price=100.0,
        strike=95.0,
        time_to_expiry_years=0.5,
        volatility_decimal=0.20,
        continuously_compounded_rate=0.04,
    )
    expected = call.discount_factor * (100.0 - 95.0)
    assert isclose(call.price - put.price, expected, rel_tol=1e-10)


def test_call_delta_is_positive_and_put_delta_negative() -> None:
    call = black76(
        option_type="CALL",
        futures_price=100.0,
        strike=100.0,
        time_to_expiry_years=0.25,
        volatility_decimal=0.25,
        continuously_compounded_rate=0.03,
    )
    put = black76(
        option_type="PUT",
        futures_price=100.0,
        strike=100.0,
        time_to_expiry_years=0.25,
        volatility_decimal=0.25,
        continuously_compounded_rate=0.03,
    )
    assert call.delta > 0
    assert put.delta < 0
    assert call.gamma > 0
    assert put.gamma > 0
    assert call.vega_per_vol_decimal > 0


@pytest.mark.parametrize(
    "field,value",
    [
        ("futures_price", 0.0),
        ("strike", 0.0),
        ("time_to_expiry_years", 0.0),
        ("volatility_decimal", 0.0),
    ],
)
def test_invalid_inputs_are_rejected(field: str, value: float) -> None:
    args = dict(
        option_type="CALL",
        futures_price=100.0,
        strike=100.0,
        time_to_expiry_years=0.25,
        volatility_decimal=0.25,
        continuously_compounded_rate=0.03,
    )
    args[field] = value
    with pytest.raises(ValueError):
        black76(**args)
