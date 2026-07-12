"""News Intelligence contracts.

Architecture-stage code only.
"""

from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class RiskLevel(str, Enum):
    NONE = "NONE"
    LOW = "LOW"
    MODERATE = "MODERATE"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"
    UNKNOWN = "UNKNOWN"


class RecommendedAction(str, Enum):
    NORMAL = "NORMAL"
    MONITOR = "MONITOR"
    CAUTION_NEW_ENTRY = "CAUTION_NEW_ENTRY"
    REDUCE_NEW_ENTRY_RISK = "REDUCE_NEW_ENTRY_RISK"
    BLOCK_NEW_ENTRY = "BLOCK_NEW_ENTRY"
    EXPIRE_PENDING_SIGNAL = "EXPIRE_PENDING_SIGNAL"
    REVIEW_REQUIRED = "REVIEW_REQUIRED"
    TRADE_WARNING_ONLY = "TRADE_WARNING_ONLY"


class RawNewsItem(StrictModel):
    raw_item_id: str
    source_id: str
    source_native_id: str
    source_class: str
    title: str
    body_reference: str | None = None
    language: str | None = None
    source_publication_time: datetime
    source_update_time: datetime | None = None
    provider_first_seen_time: datetime
    sixeyes_received_time: datetime
    canonical_reference: str
    original_source_reference: str | None = None
    content_hash: str
    storage_policy: str
    lifecycle_state: str
    adapter_version: str
    warnings: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_times(self) -> "RawNewsItem":
        if self.provider_first_seen_time < self.source_publication_time:
            self.warnings.append("FIRST_SEEN_BEFORE_PUBLICATION")
        if self.sixeyes_received_time < self.provider_first_seen_time:
            raise ValueError("SixEyes received time cannot precede provider first seen")
        return self


class NormalizedNewsEvent(StrictModel):
    news_event_id: str
    event_type: str
    event_category: str
    event_status: str
    headline: str
    summary: str | None = None
    scheduled: bool
    scheduled_time: datetime | None = None
    event_start_time: datetime | None = None
    event_end_time: datetime | None = None
    first_seen_time: datetime
    last_updated_time: datetime
    countries: list[str] = Field(default_factory=list)
    regions: list[str] = Field(default_factory=list)
    organizations: list[str] = Field(default_factory=list)
    assets: list[str] = Field(default_factory=list)
    commodities: list[str] = Field(default_factory=list)
    topics: list[str] = Field(default_factory=list)
    source_item_ids: list[str]
    primary_source_item_ids: list[str] = Field(default_factory=list)
    verification_state: str
    event_confidence: Decimal = Field(ge=0, le=1)
    normalization_version: str

    @model_validator(mode="after")
    def validate_scheduled(self) -> "NormalizedNewsEvent":
        if self.scheduled and self.scheduled_time is None:
            raise ValueError("scheduled event requires scheduled_time")
        if self.last_updated_time < self.first_seen_time:
            raise ValueError("last update cannot precede first seen")
        if not self.source_item_ids:
            raise ValueError("normalized event requires source items")
        return self


class NewsCluster(StrictModel):
    news_cluster_id: str
    member_event_ids: list[str]
    primary_event_id: str
    independent_source_count: int = Field(ge=0)
    original_source_count: int = Field(ge=0)
    authority_distribution: dict[str, int]
    first_seen_time: datetime
    latest_update_time: datetime
    conflicts: list[str] = Field(default_factory=list)
    corrections: list[str] = Field(default_factory=list)
    retractions: list[str] = Field(default_factory=list)
    cluster_confidence: Decimal = Field(ge=0, le=1)
    deduplication_version: str

    @model_validator(mode="after")
    def validate_membership(self) -> "NewsCluster":
        if not self.member_event_ids:
            raise ValueError("cluster requires members")
        if self.primary_event_id not in self.member_event_ids:
            raise ValueError("primary event must be a cluster member")
        return self


class MarketRelevance(StrictModel):
    market_relevance_id: str
    news_cluster_id: str
    instrument: Literal["NQ", "GC"]
    relevance_score: Decimal = Field(ge=0, le=100)
    relevance_level: RiskLevel
    relevance_channels: list[str]
    directional_bias: Literal["BULLISH", "BEARISH", "MIXED", "NEUTRAL", "UNKNOWN"]
    directional_confidence: Decimal = Field(ge=0, le=1)
    expected_volatility: str
    expected_duration: str
    supporting_rules: list[str]
    model_reference: str | None = None
    quality_state: str
    warnings: list[str] = Field(default_factory=list)
    created_at: datetime
    expires_at: datetime

    @model_validator(mode="after")
    def validate_expiry(self) -> "MarketRelevance":
        if self.expires_at <= self.created_at:
            raise ValueError("relevance must expire after creation")
        return self


class NewsRiskAssessment(StrictModel):
    news_risk_id: str
    news_cluster_id: str
    instrument: Literal["NQ", "GC"]
    signal_id: str | None = None
    account_id: str | None = None
    risk_level: RiskLevel
    risk_score: Decimal = Field(ge=0, le=100)
    scheduled: bool
    breaking: bool
    risk_window_start: datetime
    risk_window_end: datetime
    primary_event_time: datetime | None = None
    event_category: str
    relevance_score: Decimal = Field(ge=0, le=100)
    source_confidence: Decimal = Field(ge=0, le=1)
    event_confidence: Decimal = Field(ge=0, le=1)
    verification_state: str
    expected_volatility: str
    recommended_action: RecommendedAction
    reason_codes: list[str]
    conflicts: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    created_at: datetime
    expires_at: datetime
    methodology_version: str

    @model_validator(mode="after")
    def validate_window_and_action(self) -> "NewsRiskAssessment":
        if self.risk_window_end <= self.risk_window_start:
            raise ValueError("risk window must end after start")
        if self.expires_at <= self.created_at:
            raise ValueError("assessment must expire after creation")
        if self.risk_level == RiskLevel.NONE and self.recommended_action not in {
            RecommendedAction.NORMAL,
            RecommendedAction.MONITOR,
        }:
            raise ValueError("NONE risk cannot require a hard action")
        if self.risk_level == RiskLevel.UNKNOWN and self.recommended_action == RecommendedAction.NORMAL:
            raise ValueError("UNKNOWN risk cannot be NORMAL")
        return self
