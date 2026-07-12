"""Options exposure normalization helpers.

These functions calculate unsigned or explicitly signed exposures.
They never infer dealer sign automatically.
"""

from dataclasses import dataclass
from enum import Enum


class ExposureStatus(str, Enum):
    VALID = "VALID"
    VALID_ZERO = "VALID_ZERO"
    UNAVAILABLE = "UNAVAILABLE"
    DEGRADED = "DEGRADED"
    REJECTED = "REJECTED"


@dataclass(frozen=True)
class ExposureResult:
    value: float | None
    status: ExposureStatus
    unit: str
    warnings: tuple[str, ...] = ()


def _validate_common(
    *,
    open_interest: int,
    contract_multiplier: float,
) -> None:
    if open_interest < 0:
        raise ValueError("open_interest cannot be negative")
    if contract_multiplier <= 0:
        raise ValueError("contract_multiplier must be positive")


def raw_gamma_exposure(
    *,
    gamma: float | None,
    open_interest: int,
    contract_multiplier: float,
) -> ExposureResult:
    _validate_common(
        open_interest=open_interest,
        contract_multiplier=contract_multiplier,
    )
    if gamma is None:
        return ExposureResult(
            value=None,
            status=ExposureStatus.UNAVAILABLE,
            unit="DELTA_PER_PRICE_UNIT",
            warnings=("Gamma unavailable.",),
        )
    value = gamma * open_interest * contract_multiplier
    return ExposureResult(
        value=value,
        status=ExposureStatus.VALID_ZERO if value == 0 else ExposureStatus.VALID,
        unit="DELTA_PER_PRICE_UNIT",
    )


def dollar_gamma_one_percent(
    *,
    gamma: float | None,
    open_interest: int,
    contract_multiplier: float,
    reference_price: float,
) -> ExposureResult:
    _validate_common(
        open_interest=open_interest,
        contract_multiplier=contract_multiplier,
    )
    if reference_price <= 0:
        raise ValueError("reference_price must be positive")
    if gamma is None:
        return ExposureResult(
            value=None,
            status=ExposureStatus.UNAVAILABLE,
            unit="USD_PER_1PCT_MOVE",
            warnings=("Gamma unavailable.",),
        )
    value = (
        gamma
        * open_interest
        * contract_multiplier
        * reference_price
        * reference_price
        * 0.01
    )
    return ExposureResult(
        value=value,
        status=ExposureStatus.VALID_ZERO if value == 0 else ExposureStatus.VALID,
        unit="USD_PER_1PCT_MOVE",
    )


def delta_notional(
    *,
    delta: float | None,
    open_interest: int,
    contract_multiplier: float,
    reference_price: float,
) -> ExposureResult:
    _validate_common(
        open_interest=open_interest,
        contract_multiplier=contract_multiplier,
    )
    if reference_price <= 0:
        raise ValueError("reference_price must be positive")
    if delta is None:
        return ExposureResult(
            value=None,
            status=ExposureStatus.UNAVAILABLE,
            unit="USD_NOTIONAL",
            warnings=("Delta unavailable.",),
        )
    value = (
        delta
        * open_interest
        * contract_multiplier
        * reference_price
    )
    return ExposureResult(
        value=value,
        status=ExposureStatus.VALID_ZERO if value == 0 else ExposureStatus.VALID,
        unit="USD_NOTIONAL",
    )


def apply_explicit_position_sign(
    result: ExposureResult,
    *,
    dealer_position_sign: int | None,
) -> ExposureResult:
    if result.value is None:
        return result
    if dealer_position_sign is None:
        return ExposureResult(
            value=None,
            status=ExposureStatus.UNAVAILABLE,
            unit=result.unit,
            warnings=result.warnings + ("Dealer position sign is unknown.",),
        )
    if dealer_position_sign not in {-1, 1}:
        raise ValueError("dealer_position_sign must be -1, +1, or None")
    value = result.value * dealer_position_sign
    return ExposureResult(
        value=value,
        status=ExposureStatus.VALID_ZERO if value == 0 else ExposureStatus.VALID,
        unit=result.unit,
        warnings=result.warnings,
    )
