"""Options and Dealer Intelligence contracts.

Architecture-stage code only.
"""

from datetime import datetime
from enum import Enum
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class SourceClass(str, Enum):
    RAW_PROVIDER = "RAW_PROVIDER"
    PROVIDER_DERIVED = "PROVIDER_DERIVED"
    SIXEYES_DERIVED = "SIXEYES_DERIVED"
    SIXEYES_HEURISTIC = "SIXEYES_HEURISTIC"
    MODEL_OUTPUT = "MODEL_OUTPUT"
    HUMAN_CONFIRMED = "HUMAN_CONFIRMED"
    UNAVAILABLE = "UNAVAILABLE"


class OptionType(str, Enum):
    CALL = "CALL"
    PUT = "PUT"


class CertificationState(str, Enum):
    DRAFT = "DRAFT"
    VALIDATING = "VALIDATING"
    CERTIFIED = "CERTIFIED"
    CERTIFIED_WITH_WARNINGS = "CERTIFIED_WITH_WARNINGS"
    DEGRADED = "DEGRADED"
    REJECTED = "REJECTED"
    STALE = "STALE"
    EXPIRED = "EXPIRED"
    ARCHIVED = "ARCHIVED"


class OptionContract(StrictModel):
    option_contract_id: str
    root_symbol: str
    underlying_instrument: Literal["NQ", "GC"]
    underlying_contract_id: str
    provider_symbol: str | None = None
    exchange_symbol: str | None = None
    option_type: OptionType
    strike: float = Field(gt=0)
    expiration_timestamp: datetime
    last_trade_timestamp: datetime | None = None
    exercise_style: str
    settlement_style: str
    contract_multiplier: float = Field(gt=0)
    minimum_price_increment: float = Field(gt=0)
    currency: Literal["USD"] = "USD"
    calendar_id: str
    series_type: str
    is_zero_dte: bool
    specification_version: str
    verification_status: str
    source_references: list[str]


class OptionGreekSet(StrictModel):
    implied_volatility: float | None = Field(default=None, ge=0)
    delta: float | None = None
    gamma: float | None = None
    vega: float | None = None
    theta: float | None = None
    rho: float | None = None
    vanna: float | None = None
    charm: float | None = None
    methodology_id: str
    source_class: SourceClass
    calculated_at: datetime
    unit_metadata: dict[str, str]
    warnings: list[str] = []


class OptionContractSnapshot(StrictModel):
    option_contract_id: str
    bid: float | None = Field(default=None, ge=0)
    ask: float | None = Field(default=None, ge=0)
    last: float | None = Field(default=None, ge=0)
    bid_size: int | None = Field(default=None, ge=0)
    ask_size: int | None = Field(default=None, ge=0)
    trade_volume: int | None = Field(default=None, ge=0)
    open_interest: int | None = Field(default=None, ge=0)
    open_interest_as_of: datetime | None = None
    settlement: float | None = Field(default=None, ge=0)
    greeks: OptionGreekSet | None = None
    field_timestamps: dict[str, datetime]
    quality_warnings: list[str] = []

    @model_validator(mode="after")
    def validate_quote(self) -> "OptionContractSnapshot":
        if self.bid is not None and self.ask is not None and self.ask < self.bid:
            raise ValueError("ask cannot be below bid without explicit crossed-market state")
        if self.open_interest is not None and self.open_interest_as_of is None:
            raise ValueError("open_interest requires open_interest_as_of")
        return self


class OptionChainSnapshot(StrictModel):
    chain_snapshot_id: str
    instrument: Literal["NQ", "GC"]
    underlying_contract_id: str
    underlying_reference_price: float = Field(gt=0)
    underlying_reference_type: str
    valuation_timestamp: datetime
    provider_id: str
    plugin_id: str | None = None
    chain_schema_version: str
    adapter_version: str
    contracts: list[OptionContractSnapshot]
    completeness: float = Field(ge=0, le=1)
    quality_state: str
    freshness_state: str
    warnings: list[str] = []


class ExposureValue(StrictModel):
    exposure_id: str
    analytic_type: Literal[
        "RAW_GAMMA", "DOLLAR_GAMMA_1PCT", "DELTA_NOTIONAL",
        "VANNA_EXPOSURE", "CHARM_EXPOSURE"
    ]
    methodology_id: str
    methodology_version: str
    value: float | None
    unit: str
    dealer_position_assumption: str
    sign_convention: str
    status: Literal["VALID", "VALID_ZERO", "UNAVAILABLE", "DEGRADED", "REJECTED"]
    warnings: list[str] = []


class DealerScenarioAssessment(StrictModel):
    dealer_assessment_id: str
    instrument: Literal["NQ", "GC"]
    underlying_contract_id: str
    valuation_timestamp: datetime
    assumption_class: str
    methodology_id: str
    sign_confidence: float = Field(ge=0, le=1)
    exposure_confidence: float = Field(ge=0, le=1)
    scenario_results: list[dict[str, Any]]
    quality_state: str
    freshness_state: str
    warnings: list[str]
    source_artifact_ids: list[str]
