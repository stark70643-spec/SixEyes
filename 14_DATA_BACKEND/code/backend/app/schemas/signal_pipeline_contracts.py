"""Signal candidate, QA, activation, lifecycle, and outcome contracts.

Architecture-stage code only.
"""

from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Any, Literal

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


class Tradability(str, Enum):
    TRADABLE = "TRADABLE"
    NOT_TRADABLE = "NOT_TRADABLE"
    CONSUMED = "CONSUMED"


class UserAction(str, Enum):
    NONE = "NONE"
    WATCHING = "WATCHING"
    IGNORED = "IGNORED"
    TAKE_TRADE_STARTED = "TAKE_TRADE_STARTED"
    TAKEN = "TAKEN"


class GateState(str, Enum):
    PASS = "PASS"
    PASS_WITH_CAUTION = "PASS_WITH_CAUTION"
    REVIEW_REQUIRED = "REVIEW_REQUIRED"
    BLOCK = "BLOCK"
    STALE = "STALE"
    UNAVAILABLE = "UNAVAILABLE"


class ActivationDecision(str, Enum):
    ACTIVATE = "ACTIVATE"
    ACTIVATE_WITH_CAUTION = "ACTIVATE_WITH_CAUTION"
    BLOCK = "BLOCK"
    RESEARCH_ONLY = "RESEARCH_ONLY"
    REVIEW_REQUIRED = "REVIEW_REQUIRED"


class PriceZone(StrictModel):
    low: Decimal
    high: Decimal

    @model_validator(mode="after")
    def validate_zone(self) -> "PriceZone":
        if self.high < self.low:
            raise ValueError("price-zone high must be >= low")
        return self


class SignalCandidate(StrictModel):
    signal_candidate_id: str
    proposed_signal_id: str | None = None
    strategy_evaluation_id: str
    strategy_id: str
    strategy_version: str
    genome_id: str | None = None
    campaign_id: str | None = None
    generation_id: str | None = None
    instrument: Literal["NQ", "GC"]
    contract_id: str
    direction: Literal["LONG", "SHORT"]
    setup_type: str
    created_at: datetime
    event_time: datetime
    entry_zone: PriceZone
    suggested_entry: Decimal
    current_price: Decimal
    maximum_chase_price: Decimal
    entry_window_start: datetime
    entry_window_end: datetime
    stop_candidate: Decimal
    structural_invalidation: dict[str, Any]
    tp1_candidate: Decimal
    tp2_candidate: Decimal
    expiry_candidate: dict[str, Any]
    invalidation_conditions: list[dict[str, Any]]
    supporting_evidence: list[str]
    negative_evidence: list[str]
    conflicts: list[str]
    missing_capabilities: list[str]
    quality_state: str
    freshness_state: str
    candidate_confidence: Decimal = Field(ge=0, le=1)
    result: Literal[
        "RESEARCH_CANDIDATE",
        "PRODUCTION_CANDIDATE",
        "BLOCKED_CANDIDATE",
        "REJECTED_CANDIDATE",
    ]
    schema_version: str

    @model_validator(mode="after")
    def validate_geometry_and_window(self) -> "SignalCandidate":
        if self.entry_window_end <= self.entry_window_start:
            raise ValueError("entry window must end after it starts")
        if self.direction == "LONG":
            if not (
                self.stop_candidate < self.suggested_entry
                < self.tp1_candidate < self.tp2_candidate
            ):
                raise ValueError("invalid LONG price geometry")
        else:
            if not (
                self.stop_candidate > self.suggested_entry
                > self.tp1_candidate > self.tp2_candidate
            ):
                raise ValueError("invalid SHORT price geometry")
        return self


class QACheck(StrictModel):
    check_id: str
    family: str
    passed: bool
    critical: bool
    reason_code: str
    warning: str | None = None


class SignalQAResult(StrictModel):
    signal_qa_result_id: str
    signal_candidate_id: str
    qa_version: str
    result: Literal["PASS", "PASS_WITH_WARNINGS", "FAIL", "REVIEW_REQUIRED"]
    score: Decimal = Field(ge=0, le=100)
    checks: list[QACheck]
    blocking_reasons: list[str]
    warnings: list[str]
    created_at: datetime
    expires_at: datetime

    @model_validator(mode="after")
    def validate_result(self) -> "SignalQAResult":
        critical_failures = [
            check for check in self.checks if check.critical and not check.passed
        ]
        if critical_failures and self.result != "FAIL":
            raise ValueError("critical QA failure requires FAIL")
        if self.expires_at <= self.created_at:
            raise ValueError("QA result must expire after creation")
        return self


class GateResult(StrictModel):
    gate_id: str
    state: GateState
    hard: bool
    reason_codes: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)


class SignalActivationDecision(StrictModel):
    activation_decision_id: str
    signal_candidate_id: str
    signal_qa_result_id: str
    news_risk_id: str
    account_rule_decision_id: str
    position_proposal_id: str
    risk_decision_id: str
    god_decision_id: str
    gate_results: list[GateResult]
    final_decision: ActivationDecision
    reason_codes: list[str]
    warnings: list[str]
    created_at: datetime
    expires_at: datetime

    @model_validator(mode="after")
    def validate_activation(self) -> "SignalActivationDecision":
        hard_failures = [
            gate for gate in self.gate_results
            if gate.hard and gate.state != GateState.PASS
        ]
        if hard_failures and self.final_decision in {
            ActivationDecision.ACTIVATE,
            ActivationDecision.ACTIVATE_WITH_CAUTION,
        }:
            raise ValueError("hard gate failure cannot activate Signal")
        if self.expires_at <= self.created_at:
            raise ValueError("activation decision must expire after creation")
        return self


class SignalLifecycleSnapshot(StrictModel):
    signal_id: str
    lifecycle_status: SignalLifecycle
    tradability_status: Tradability
    user_action_status: UserAction
    version: int = Field(ge=1)
    activated_at: datetime | None = None
    expires_at: datetime | None = None
    expired_at: datetime | None = None
    expiry_reason: str | None = None
    invalidated_at: datetime | None = None
    invalidation_reason: str | None = None
    consumed_at: datetime | None = None
    trade_id: str | None = None
    updated_at: datetime

    @model_validator(mode="after")
    def validate_state(self) -> "SignalLifecycleSnapshot":
        valid = {
            SignalLifecycle.FORMING: {Tradability.NOT_TRADABLE},
            SignalLifecycle.VALIDATING: {Tradability.NOT_TRADABLE},
            SignalLifecycle.ACTIVE: {Tradability.TRADABLE, Tradability.CONSUMED},
            SignalLifecycle.EXPIRED: {Tradability.NOT_TRADABLE},
            SignalLifecycle.INVALIDATED: {Tradability.NOT_TRADABLE},
            SignalLifecycle.BLOCKED: {Tradability.NOT_TRADABLE},
            SignalLifecycle.RESEARCH_ONLY: {Tradability.NOT_TRADABLE},
            SignalLifecycle.ARCHIVED: {Tradability.NOT_TRADABLE},
        }
        if self.tradability_status not in valid[self.lifecycle_status]:
            raise ValueError("invalid lifecycle/tradability combination")
        if self.lifecycle_status == SignalLifecycle.EXPIRED:
            if self.expired_at is None or not self.expiry_reason:
                raise ValueError("expired Signal requires time and reason")
        if self.lifecycle_status == SignalLifecycle.INVALIDATED:
            if self.invalidated_at is None or not self.invalidation_reason:
                raise ValueError("invalidated Signal requires time and reason")
        if self.tradability_status == Tradability.CONSUMED:
            if self.user_action_status != UserAction.TAKEN:
                raise ValueError("consumed Signal must be TAKEN")
            if self.consumed_at is None or not self.trade_id:
                raise ValueError("consumed Signal requires time and Trade ID")
        return self


class TheoreticalSignalOutcome(StrictModel):
    outcome_id: str
    signal_id: str
    policy_id: str
    policy_version: str
    state: str
    reference_entry_policy: str
    activation_time: datetime
    expiry_time: datetime
    theoretical_entry_time: datetime | None = None
    theoretical_entry_price: Decimal | None = None
    entry_achieved: bool
    tp1_reached: bool
    tp2_reached: bool
    stop_reached: bool
    mfe_points: Decimal
    mae_points: Decimal
    theoretical_r_result: Decimal | None = None
    theoretical_gross_pnl: Decimal | None = None
    ambiguity_reason: str | None = None
    data_quality_state: str
    source_dataset_ids: list[str]
    warnings: list[str] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime

    @model_validator(mode="after")
    def validate_outcome(self) -> "TheoreticalSignalOutcome":
        if self.expiry_time <= self.activation_time:
            raise ValueError("expiry must follow activation")
        if not self.entry_achieved and self.theoretical_entry_price is not None:
            raise ValueError("no-entry outcome cannot have entry price")
        return self
