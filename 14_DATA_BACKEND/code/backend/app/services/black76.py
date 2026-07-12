"""Black-76 candidate pricing and first-order Greeks.

This is starter deterministic code for architecture validation.
It is not a universal model for every option contract.
"""

from dataclasses import dataclass
from math import erf, exp, log, pi, sqrt


SQRT_TWO = sqrt(2.0)
SQRT_TWO_PI = sqrt(2.0 * pi)


def _normal_cdf(value: float) -> float:
    return 0.5 * (1.0 + erf(value / SQRT_TWO))


def _normal_pdf(value: float) -> float:
    return exp(-0.5 * value * value) / SQRT_TWO_PI


@dataclass(frozen=True)
class Black76Result:
    price: float
    delta: float
    gamma: float
    vega_per_vol_decimal: float
    d1: float
    d2: float
    discount_factor: float


def black76(
    *,
    option_type: str,
    futures_price: float,
    strike: float,
    time_to_expiry_years: float,
    volatility_decimal: float,
    continuously_compounded_rate: float,
) -> Black76Result:
    if futures_price <= 0:
        raise ValueError("futures_price must be positive")
    if strike <= 0:
        raise ValueError("strike must be positive")
    if time_to_expiry_years <= 0:
        raise ValueError("time_to_expiry_years must be positive")
    if volatility_decimal <= 0:
        raise ValueError("volatility_decimal must be positive")

    sqrt_t = sqrt(time_to_expiry_years)
    vol_sqrt_t = volatility_decimal * sqrt_t
    d1 = (
        log(futures_price / strike)
        + 0.5 * volatility_decimal * volatility_decimal * time_to_expiry_years
    ) / vol_sqrt_t
    d2 = d1 - vol_sqrt_t
    discount = exp(-continuously_compounded_rate * time_to_expiry_years)
    option_type_upper = option_type.upper()

    if option_type_upper == "CALL":
        price = discount * (
            futures_price * _normal_cdf(d1)
            - strike * _normal_cdf(d2)
        )
        delta = discount * _normal_cdf(d1)
    elif option_type_upper == "PUT":
        price = discount * (
            strike * _normal_cdf(-d2)
            - futures_price * _normal_cdf(-d1)
        )
        delta = discount * (_normal_cdf(d1) - 1.0)
    else:
        raise ValueError("option_type must be CALL or PUT")

    gamma = (
        discount
        * _normal_pdf(d1)
        / (futures_price * volatility_decimal * sqrt_t)
    )
    vega = discount * futures_price * _normal_pdf(d1) * sqrt_t

    return Black76Result(
        price=price,
        delta=delta,
        gamma=gamma,
        vega_per_vol_decimal=vega,
        d1=d1,
        d2=d2,
        discount_factor=discount,
    )
