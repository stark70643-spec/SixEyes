"""Architecture-stage options exposure tests."""

from app.services.options_exposure import (
    ExposureStatus,
    apply_explicit_position_sign,
    delta_notional,
    dollar_gamma_one_percent,
    raw_gamma_exposure,
)


def test_raw_gamma_exposure() -> None:
    result = raw_gamma_exposure(
        gamma=0.01,
        open_interest=100,
        contract_multiplier=20,
    )
    assert result.value == 20.0
    assert result.status == ExposureStatus.VALID


def test_missing_gamma_is_unavailable_not_zero() -> None:
    result = raw_gamma_exposure(
        gamma=None,
        open_interest=100,
        contract_multiplier=20,
    )
    assert result.value is None
    assert result.status == ExposureStatus.UNAVAILABLE


def test_valid_zero_is_distinct_from_missing() -> None:
    result = raw_gamma_exposure(
        gamma=0.0,
        open_interest=100,
        contract_multiplier=20,
    )
    assert result.value == 0.0
    assert result.status == ExposureStatus.VALID_ZERO


def test_dollar_gamma_one_percent() -> None:
    result = dollar_gamma_one_percent(
        gamma=0.001,
        open_interest=10,
        contract_multiplier=20,
        reference_price=100.0,
    )
    assert result.value == 20.0


def test_delta_notional() -> None:
    result = delta_notional(
        delta=0.5,
        open_interest=10,
        contract_multiplier=20,
        reference_price=100.0,
    )
    assert result.value == 10000.0


def test_unknown_dealer_sign_returns_unavailable_signed_exposure() -> None:
    unsigned = raw_gamma_exposure(
        gamma=0.01,
        open_interest=100,
        contract_multiplier=20,
    )
    signed = apply_explicit_position_sign(
        unsigned,
        dealer_position_sign=None,
    )
    assert signed.value is None
    assert signed.status == ExposureStatus.UNAVAILABLE


def test_explicit_negative_dealer_sign() -> None:
    unsigned = raw_gamma_exposure(
        gamma=0.01,
        open_interest=100,
        contract_multiplier=20,
    )
    signed = apply_explicit_position_sign(
        unsigned,
        dealer_position_sign=-1,
    )
    assert signed.value == -20.0
