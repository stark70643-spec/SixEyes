"""SixEyes v3 typed core contracts.

This file is architecture-stage code. It is not yet wired into a running API.
"""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class SignalLifecycle(str, Enum):
    FORMING = "FORMING"
    VALIDATING = "VALIDATING"
    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"
    INVALIDATED = "INVALIDATED"
    BLOCKED = "BLOCKED"
    RESEARCH_ONLY = "RESEARCH_ONLY"
    ARCHIVED = "ARCHIVED"


class TradabilityStatus(str, Enum):
    TRADABLE = "TRADABLE"
    NOT_TRADABLE = "NOT_TRADABLE"
    CONSUMED = "CONSUMED"


class UserActionStatus(str, Enum):
    NONE = "NONE"
    WATCHING = "WATCHING"
    TAKEN = "TAKEN"
    IGNORED = "IGNORED"


class NewsRiskLevel(str, Enum):
    NONE = "NONE"
    LOW = "LOW"
    MODERATE = "MODERATE"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"
    UNKNOWN = "UNKNOWN"


class SignalStatus(StrictModel):
    lifecycle_status: SignalLifecycle
    tradability_status: TradabilityStatus
    user_action_status: UserActionStatus = UserActionStatus.NONE
    activated_at: datetime | None = None
    expires_at: datetime | None = None
    expired_at: datetime | None = None
    expiry_reason: str | None = None
    already_taken: bool = False

    @model_validator(mode="after")
    def validate_cross_state_rules(self) -> "SignalStatus":
        if self.lifecycle_status != SignalLifecycle.ACTIVE:
            if self.tradability_status == TradabilityStatus.TRADABLE:
                raise ValueError("Only ACTIVE signals may be TRADABLE.")

        if self.lifecycle_status == SignalLifecycle.EXPIRED:
            if self.tradability_status != TradabilityStatus.NOT_TRADABLE:
                raise ValueError("EXPIRED signals must be NOT_TRADABLE.")
            if self.expired_at is None or not self.expiry_reason:
                raise ValueError("EXPIRED signals require expired_at and expiry_reason.")

        if self.already_taken and self.tradability_status != TradabilityStatus.CONSUMED:
            raise ValueError("Already-taken signals must be CONSUMED.")

        return self


class NewsRisk(StrictModel):
    level: NewsRiskLevel
    score: float = Field(ge=0, le=100)
    primary_event: str | None = None
    event_category: str | None = None
    scheduled_time: datetime | None = None
    risk_window_start: datetime | None = None
    risk_window_end: datetime | None = None
    nq_relevance: float = Field(default=0, ge=0, le=1)
    gc_relevance: float = Field(default=0, ge=0, le=1)
    expected_volatility: str = "UNKNOWN"
    source_confidence: float = Field(ge=0, le=1)
    breaking_news: bool = False
    data_freshness: str
    recommended_action: str
    summary: str = ""


class AccountContext(StrictModel):
    account_id: str
    account_type: Literal["FUNDED", "BROKER"]
    provider: str
    variant: str | None = None
    rule_profile_version: str
    maximum_contracts: int = Field(ge=0)
    suggested_contracts: int = Field(ge=0)
    risk_per_contract: float = Field(ge=0)
    total_trade_risk: float = Field(ge=0)
    daily_loss_remaining: float
    drawdown_remaining: float
    trades_remaining: int = Field(ge=0)
    daily_pnl: float
    news_trading_allowed: bool
    overnight_holding_allowed: bool
    account_rule_decision: Literal[
        "ALLOW", "ALLOW_WITH_CAUTION", "BLOCK", "REVIEW_REQUIRED"
    ]

    @model_validator(mode="after")
    def validate_contract_limit(self) -> "AccountContext":
        if self.suggested_contracts > self.maximum_contracts:
            raise ValueError("suggested_contracts exceeds maximum_contracts")
        return self


class FiredSignal(StrictModel):
    signal_id: str
    instrument: Literal["NQ", "GC"]
    direction: Literal["LONG", "SHORT"]
    strategy_id: str
    genome_id: str | None = None
    campaign_id: str | None = None
    tier: str
    created_at: datetime
    activated_at: datetime
    status: SignalStatus
    entry_zone_low: float
    entry_zone_high: float
    current_price: float
    maximum_chase_price: float
    stop_price: float
    structural_invalidation_price: float
    stop_reason: str
    tp1_price: float
    tp2_price: float
    rr_tp1: Literal[1.0] = 1.0
    rr_tp2: Literal[2.0] = 2.0
    account_context: AccountContext
    news_risk: NewsRisk
    god_score: float = Field(ge=0, le=100)
    technical_confidence: float = Field(ge=0, le=100)
    market_confidence: float = Field(ge=0, le=100)
    options_confidence: float | None = Field(default=None, ge=0, le=100)
    conflict_score: float = Field(ge=0, le=100)
    negative_evidence: list[str]
    why_direction: str
    why_now: str
    why_entry: str
    why_stop: str
    why_targets: str
    provider_health_summary: str
    data_freshness: str
    final_decision: Literal["ACTIVE_TRADABLE", "BLOCKED", "RESEARCH_ONLY"]

    @model_validator(mode="after")
    def validate_fired_state(self) -> "FiredSignal":
        if self.status.lifecycle_status != SignalLifecycle.ACTIVE:
            raise ValueError("A FiredSignal must be ACTIVE.")
        if self.status.tradability_status != TradabilityStatus.TRADABLE:
            raise ValueError("A FiredSignal must be TRADABLE.")
        if self.final_decision != "ACTIVE_TRADABLE":
            raise ValueError("A FiredSignal final_decision must be ACTIVE_TRADABLE.")
        if self.account_context.account_rule_decision == "BLOCK":
            raise ValueError("A blocked AccountContext cannot produce a FiredSignal.")
        if self.news_risk.recommended_action == "BLOCK_ENTRY":
            raise ValueError("BLOCK_ENTRY NewsRisk cannot produce a FiredSignal.")
        return self


class TradeState(str, Enum):
    PENDING_ENTRY = "PENDING_ENTRY"
    OPEN = "OPEN"
    PARTIALLY_CLOSED = "PARTIALLY_CLOSED"
    BREAKEVEN = "BREAKEVEN"
    CLOSED_WIN = "CLOSED_WIN"
    CLOSED_LOSS = "CLOSED_LOSS"
    CLOSED_MANUAL = "CLOSED_MANUAL"
    CANCELLED = "CANCELLED"


class Trade(StrictModel):
    trade_id: str
    signal_id: str
    account_id: str
    instrument: Literal["NQ", "GC"]
    direction: Literal["LONG", "SHORT"]
    actual_entry: float
    contracts: int = Field(ge=1)
    actual_stop: float
    actual_tp1: float
    actual_tp2: float | None = None
    commission: float = Field(default=0, ge=0)
    exchange_fees: float = Field(default=0, ge=0)
    slippage_cost: float = Field(default=0, ge=0)
    realized_pnl: float = 0
    unrealized_pnl: float = 0
    state: TradeState
