"""God Engine, Governance, and Runtime Control contracts.

Architecture-stage code only.
"""

from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class RuntimeState(str, Enum):
    HEALTHY = "HEALTHY"
    DEGRADED = "DEGRADED"
    PAUSED = "PAUSED"
    BLOCKED = "BLOCKED"
    HALTED = "HALTED"
    QUARANTINED = "QUARANTINED"
    FROZEN = "FROZEN"
    UNKNOWN = "UNKNOWN"


class GodDecisionState(str, Enum):
    APPROVE = "APPROVE"
    APPROVE_WITH_CAUTION = "APPROVE_WITH_CAUTION"
    REJECT = "REJECT"
    REVIEW_REQUIRED = "REVIEW_REQUIRED"
    RESEARCH_ONLY = "RESEARCH_ONLY"
    HALT_SCOPE = "HALT_SCOPE"


class EvidenceTrustAssessment(StrictModel):
    trust_assessment_id: str
    evidence_id: str
    evidence_type: str
    source_class: str
    required: bool
    critical: bool
    minimum_trust: Decimal = Field(ge=0, le=1)
    dimensions: dict[str, Decimal]
    penalties: dict[str, Decimal]
    trust_score: Decimal | None = Field(default=None, ge=0, le=1)
    trust_level: str
    usable: bool
    reason_codes: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    methodology_version: str
    created_at: datetime
    expires_at: datetime

    @model_validator(mode="after")
    def validate_assessment(self) -> "EvidenceTrustAssessment":
        if self.expires_at <= self.created_at:
            raise ValueError("trust assessment must expire after creation")
        if self.required and self.usable and self.trust_score is None:
            raise ValueError("usable required evidence needs trust score")
        if (
            self.usable
            and self.trust_score is not None
            and self.trust_score < self.minimum_trust
        ):
            raise ValueError("usable evidence cannot be below minimum trust")
        return self


class EngineHealthSnapshot(StrictModel):
    health_snapshot_id: str
    scope_type: str
    scope_id: str
    capability: str
    dimensions: dict[str, Decimal]
    weights: dict[str, Decimal]
    health_score: Decimal = Field(ge=0, le=100)
    observed_state: RuntimeState
    effective_state: RuntimeState
    blocking_reasons: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    active_directive_ids: list[str] = Field(default_factory=list)
    methodology_version: str
    observed_at: datetime
    expires_at: datetime

    @model_validator(mode="after")
    def validate_health(self) -> "EngineHealthSnapshot":
        if self.expires_at <= self.observed_at:
            raise ValueError("health snapshot must expire after observation")
        if self.effective_state in {
            RuntimeState.BLOCKED,
            RuntimeState.HALTED,
            RuntimeState.QUARANTINED,
            RuntimeState.FROZEN,
        } and not self.blocking_reasons:
            raise ValueError("restrictive health state requires reason")
        return self


class RuntimeDirective(StrictModel):
    directive_id: str
    scope_type: str
    scope_id: str
    target_state: RuntimeState
    reason_code: str
    description: str
    source: str
    severity: str
    created_by: str
    created_at: datetime
    effective_at: datetime
    expires_at: datetime | None = None
    release_requirements: list[str]
    approval_ids: list[str] = Field(default_factory=list)
    audit_reference: str | None = None

    @model_validator(mode="after")
    def validate_directive(self) -> "RuntimeDirective":
        if self.expires_at is not None and self.expires_at <= self.effective_at:
            raise ValueError("directive expiry must follow effective time")
        if self.target_state == RuntimeState.HEALTHY:
            raise ValueError("HEALTHY is produced by release, not restrictive directive")
        return self


class GodDecision(StrictModel):
    god_decision_id: str
    signal_candidate_id: str
    policy_id: str
    policy_version: str
    evidence_trust_assessment_ids: list[str]
    conflict_ids: list[str]
    health_snapshot_ids: list[str]
    runtime_directive_ids: list[str]
    hard_block_records: list[dict[str, Any]]
    god_score: Decimal = Field(ge=0, le=100)
    score_components: dict[str, Decimal]
    confidence_ceiling: Decimal = Field(ge=0, le=100)
    decision: GodDecisionState
    reason_codes: list[str]
    warnings: list[str] = Field(default_factory=list)
    strongest_support: list[str] = Field(default_factory=list)
    strongest_opposition: list[str] = Field(default_factory=list)
    unavailable_required_evidence: list[str] = Field(default_factory=list)
    created_at: datetime
    expires_at: datetime
    decision_trace_id: str

    @model_validator(mode="after")
    def validate_decision(self) -> "GodDecision":
        if self.expires_at <= self.created_at:
            raise ValueError("God decision must expire after creation")
        if self.god_score > self.confidence_ceiling:
            raise ValueError("God Score cannot exceed confidence ceiling")
        if self.hard_block_records and self.decision in {
            GodDecisionState.APPROVE,
            GodDecisionState.APPROVE_WITH_CAUTION,
        }:
            raise ValueError("hard block cannot be approved")
        if self.unavailable_required_evidence and self.decision == GodDecisionState.APPROVE:
            raise ValueError("missing required evidence cannot receive APPROVE")
        return self


class DriftAlert(StrictModel):
    drift_alert_id: str
    drift_type: str
    scope: dict[str, str]
    metric: str
    baseline_reference: str
    current_reference: str
    observed_change: dict[str, Decimal]
    severity: str
    confidence: Decimal = Field(ge=0, le=1)
    state: str
    production_impact: str
    recommended_runtime_action: str
    recommended_research_action: str
    created_at: datetime
    expires_at: datetime

    @model_validator(mode="after")
    def validate_expiry(self) -> "DriftAlert":
        if self.expires_at <= self.created_at:
            raise ValueError("drift alert must expire after creation")
        return self
