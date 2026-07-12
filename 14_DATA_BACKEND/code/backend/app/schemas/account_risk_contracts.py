"""Account and deterministic-risk contracts.

Architecture-stage code only.
"""

from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class AccountType(str, Enum):
    FUNDED = "FUNDED"
    BROKER = "BROKER"


class AccountStatus(str, Enum):
    DRAFT = "DRAFT"
    RULES_RESEARCHING = "RULES_RESEARCHING"
    RULES_REVIEW_REQUIRED = "RULES_REVIEW_REQUIRED"
    CONFIGURED = "CONFIGURED"
    ACTIVE = "ACTIVE"
    DEGRADED = "DEGRADED"
    PAUSED = "PAUSED"
    BREACHED = "BREACHED"
    CLOSED = "CLOSED"
    ARCHIVED = "ARCHIVED"


class Decision(str, Enum):
    ALLOW = "ALLOW"
    ALLOW_WITH_CAUTION = "ALLOW_WITH_CAUTION"
    REVIEW_REQUIRED = "REVIEW_REQUIRED"
    BLOCK = "BLOCK"


class AccountSnapshot(StrictModel):
    account_id: str
    account_type: AccountType
    display_name: str
    provider: str
    program_or_broker: str
    variant: str | None = None
    stage: str | None = None
    status: AccountStatus
    currency: Literal["USD"] = "USD"
    active_rule_profile_id: str
    active_rule_profile_version: str
    risk_policy_id: str
    daily_state_id: str
    connection_status: str
    credential_reference: str | None = None
    permissions: list[str] = Field(default_factory=list)
    last_verified_at: datetime
    warnings: list[str] = Field(default_factory=list)


class FundedRuleProfile(StrictModel):
    rule_profile_id: str
    account_id: str
    provider: str
    program: str
    variant: str
    stage: str
    version: str
    status: str
    effective_from: datetime
    effective_to: datetime | None = None
    source_record_ids: list[str]
    overall_confidence: Decimal = Field(ge=0, le=1)
    conflicts: list[dict[str, Any]] = Field(default_factory=list)
    unknown_critical_rules: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    rules: dict[str, Any]
    verified_at: datetime | None = None
    reviewed_by: str | None = None

    @model_validator(mode="after")
    def validate_active_profile(self) -> "FundedRuleProfile":
        if self.status == "ACTIVE":
            if self.verified_at is None or not self.reviewed_by:
                raise ValueError("ACTIVE Rule Profile requires verification and reviewer")
            if self.unknown_critical_rules:
                raise ValueError("ACTIVE Rule Profile cannot contain unknown critical rules")
            if any(conflict.get("critical") for conflict in self.conflicts):
                raise ValueError("ACTIVE Rule Profile cannot contain critical conflict")
        return self


class UserRiskPolicy(StrictModel):
    risk_policy_id: str
    name: str
    version: str
    currency: Literal["USD"] = "USD"
    max_risk_per_trade: Decimal = Field(ge=0)
    max_daily_loss: Decimal = Field(ge=0)
    max_daily_trades: int = Field(ge=0)
    max_open_contracts: int = Field(ge=0)
    max_total_open_risk: Decimal = Field(ge=0)
    minimum_reward_to_risk: Decimal = Field(default=Decimal("1"), ge=1)
    max_instrument_contracts: dict[str, int] = Field(default_factory=dict)
    allowed_sessions: list[str] = Field(default_factory=list)
    news_policy: dict[str, Any] = Field(default_factory=dict)
    overnight_policy: dict[str, Any] = Field(default_factory=dict)
    instrument_limits: dict[str, Any] = Field(default_factory=dict)
    effective_from: datetime
    effective_to: datetime | None = None
    status: str


class DailyAccountState(StrictModel):
    daily_state_id: str
    account_id: str
    trading_date: date
    rule_profile_version: str
    risk_policy_version: str
    starting_balance: Decimal
    current_balance: Decimal
    realized_pnl: Decimal
    unrealized_pnl: Decimal
    high_water_mark: Decimal
    daily_loss_remaining: Decimal
    drawdown_remaining: Decimal
    confirmed_trades_taken: int = Field(ge=0)
    trades_remaining: int = Field(ge=0)
    open_contracts: int = Field(ge=0)
    open_risk: Decimal = Field(ge=0)
    profit_lock_state: str
    breach_state: str
    source_timestamp: datetime
    freshness_state: str
    created_at: datetime
    updated_at: datetime


class BudgetConstraint(StrictModel):
    name: str
    monetary_budget: Decimal | None = Field(default=None, ge=0)
    contract_cap: int | None = Field(default=None, ge=0)
    reserve: Decimal = Field(default=Decimal("0"), ge=0)
    applicable: bool = True
    verified: bool = True


class PositionProposal(StrictModel):
    position_proposal_id: str
    signal_id: str
    account_id: str
    instrument: Literal["NQ", "GC"]
    contract_id: str
    direction: Literal["LONG", "SHORT"]
    entry_price: Decimal
    stop_price: Decimal
    tp1_price: Decimal
    tp2_price: Decimal | None = None
    risk_per_contract: Decimal = Field(gt=0)
    cost_adjusted_risk_per_contract: Decimal = Field(gt=0)
    suggested_contracts: int = Field(ge=0)
    maximum_contracts: int = Field(ge=0)
    total_suggested_risk: Decimal = Field(ge=0)
    budget_constraints: list[BudgetConstraint]
    reward_to_risk_tp1: Decimal
    reward_to_risk_tp2: Decimal | None = None
    decision: Decision
    reason_codes: list[str]
    warnings: list[str] = Field(default_factory=list)
    created_at: datetime
    expires_at: datetime

    @model_validator(mode="after")
    def validate_proposal(self) -> "PositionProposal":
        if self.suggested_contracts > self.maximum_contracts:
            raise ValueError("suggested contracts cannot exceed maximum")
        if self.reward_to_risk_tp1 < Decimal("1"):
            raise ValueError("TP1 reward-to-risk must be at least 1")
        if self.maximum_contracts == 0 and self.decision != Decision.BLOCK:
            raise ValueError("zero maximum contracts requires BLOCK")
        return self
