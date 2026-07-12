"""Instrument and canonical market-data contracts.

Architecture-stage code only.
"""

from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class VerificationStatus(str, Enum):
    VERIFIED = "VERIFIED"
    PROVIDER_DOCUMENTED = "PROVIDER_DOCUMENTED"
    USER_CONFIRMED = "USER_CONFIRMED"
    OUTDATED = "OUTDATED"
    CONFLICTED = "CONFLICTED"
    UNKNOWN = "UNKNOWN"


class InstrumentSpec(StrictModel):
    instrument_id: str
    root_symbol: Literal["NQ", "GC"]
    display_name: str
    exchange: str
    currency: Literal["USD"] = "USD"
    quote_unit: str
    contract_unit: Decimal = Field(gt=0)
    contract_multiplier: Decimal = Field(gt=0)
    minimum_price_increment: Decimal = Field(gt=0)
    tick_value: Decimal = Field(gt=0)
    point_value: Decimal = Field(gt=0)
    price_decimal_places: int = Field(ge=0)
    quantity_unit: str = "CONTRACT"
    settlement_type: str
    calendar_id: str
    roll_policy_id: str
    active: bool
    effective_from: date
    effective_to: date | None = None
    specification_version: str
    verification_status: VerificationStatus
    verified_at: datetime
    source_references: list[str]

    @model_validator(mode="after")
    def validate_tick_economics(self) -> "InstrumentSpec":
        expected_tick_value = self.minimum_price_increment * self.point_value
        tolerance = Decimal("0.000001")
        if abs(expected_tick_value - self.tick_value) > tolerance:
            raise ValueError(
                "tick_value must equal minimum_price_increment × point_value"
            )
        return self


class MarketEventType(str, Enum):
    TRADE = "TRADE"
    QUOTE = "QUOTE"
    BOOK_SNAPSHOT = "BOOK_SNAPSHOT"
    BOOK_DELTA = "BOOK_DELTA"
    BAR = "BAR"
    OPEN_INTEREST = "OPEN_INTEREST"
    SETTLEMENT = "SETTLEMENT"
    CONTRACT_STATUS = "CONTRACT_STATUS"
    SESSION_STATUS = "SESSION_STATUS"
    OPTIONS_CHAIN = "OPTIONS_CHAIN"
    OPTIONS_ANALYTIC = "OPTIONS_ANALYTIC"
    NEWS_REFERENCE = "NEWS_REFERENCE"
    ECONOMIC_EVENT_REFERENCE = "ECONOMIC_EVENT_REFERENCE"


class EventQuality(str, Enum):
    VALID = "VALID"
    VALID_WITH_WARNINGS = "VALID_WITH_WARNINGS"
    INVALID = "INVALID"
    QUARANTINED = "QUARANTINED"


class CanonicalMarketEvent(StrictModel):
    market_event_id: str
    event_type: MarketEventType
    instrument: Literal["NQ", "GC"]
    contract_id: str
    exchange_timestamp: datetime | None = None
    provider_timestamp: datetime | None = None
    ingestion_timestamp: datetime
    processing_timestamp: datetime
    provider_id: str
    plugin_id: str | None = None
    provider_sequence: int | None = None
    canonical_sequence: int | None = None
    schema_version: str
    adapter_version: str
    quality_state: EventQuality
    quality_warnings: list[str] = []
    session_id: str
    trading_date: date
    correlation_id: str | None = None
    payload: dict[str, Any]
