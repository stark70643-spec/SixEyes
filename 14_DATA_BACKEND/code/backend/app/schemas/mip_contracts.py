"""Market Intelligence Platform contracts.

Architecture-stage code only.
"""

from datetime import datetime
from enum import Enum
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class CertificationState(str, Enum):
    DRAFT = "DRAFT"
    VALIDATING = "VALIDATING"
    CERTIFIED = "CERTIFIED"
    CERTIFIED_WITH_WARNINGS = "CERTIFIED_WITH_WARNINGS"
    DEGRADED = "DEGRADED"
    REJECTED = "REJECTED"
    STALE = "STALE"
    ARCHIVED = "ARCHIVED"


class QualityState(str, Enum):
    PASS = "PASS"
    PASS_WITH_WARNINGS = "PASS_WITH_WARNINGS"
    FAIL = "FAIL"
    UNKNOWN = "UNKNOWN"


class FreshnessState(str, Enum):
    LIVE = "LIVE"
    FRESH = "FRESH"
    AGING = "AGING"
    STALE = "STALE"
    EXPIRED = "EXPIRED"
    UNKNOWN = "UNKNOWN"


class ProviderHealthState(str, Enum):
    HEALTHY = "HEALTHY"
    WARNING = "WARNING"
    DEGRADED = "DEGRADED"
    STALE = "STALE"
    CRITICAL = "CRITICAL"
    FAILED = "FAILED"
    DISABLED = "DISABLED"
    UNKNOWN = "UNKNOWN"


class EvidenceEnvelope(StrictModel):
    evidence_id: str
    evidence_type: str
    evidence_class: Literal[
        "MEASURED",
        "DERIVED",
        "HEURISTIC",
        "PROVIDER_DERIVED",
        "MODEL_OUTPUT",
        "HUMAN_CONFIRMED",
        "COMPOSITE",
    ]
    source_component: str
    source_artifact_id: str | None = None
    instrument: Literal["NQ", "GC"]
    contract_id: str | None = None
    event_time: datetime
    effective_from: datetime | None = None
    effective_to: datetime | None = None
    created_at: datetime
    fresh_until: datetime | None = None
    value_reference: str | None = None
    confidence: float = Field(ge=0, le=1)
    quality_state: QualityState
    provider_health_state: ProviderHealthState
    freshness_state: FreshnessState
    verification_state: str
    warnings: list[str] = []
    conflicts: list[str] = []
    negative_evidence: list[str] = []
    missing_capabilities: list[str] = []
    formula_versions: list[str] = []
    model_versions: list[str] = []
    source_lineage: list[str]


class MarketState(StrictModel):
    market_state_id: str
    instrument: Literal["NQ", "GC"]
    contract_id: str
    event_time: datetime
    created_at: datetime
    state_version: str
    certification_state: CertificationState
    overall_confidence: float = Field(ge=0, le=1)
    price_state: dict[str, Any]
    volatility_state: dict[str, Any]
    volume_state: dict[str, Any]
    order_flow_state: dict[str, Any]
    liquidity_state: dict[str, Any]
    session_state: dict[str, Any]
    options_state: dict[str, Any]
    news_state: dict[str, Any]
    data_trust_state: dict[str, Any]
    supporting_evidence: list[str]
    negative_evidence: list[str]
    conflicts: list[str]
    warnings: list[str]
    fresh_until: datetime

    @model_validator(mode="after")
    def validate_certification(self) -> "MarketState":
        if self.certification_state == CertificationState.CERTIFIED and self.warnings:
            raise ValueError(
                "CERTIFIED MarketState cannot contain warnings; use CERTIFIED_WITH_WARNINGS."
            )
        if self.certification_state in {
            CertificationState.CERTIFIED,
            CertificationState.CERTIFIED_WITH_WARNINGS,
        } and not self.supporting_evidence:
            raise ValueError("Certified MarketState requires supporting evidence.")
        return self


class MarketContext(StrictModel):
    market_context_id: str
    market_state_id: str
    instrument: Literal["NQ", "GC"]
    contract_id: str
    event_time: datetime
    context_version: str
    certification_state: CertificationState
    overall_confidence: float = Field(ge=0, le=1)
    timeframe_alignment: dict[str, Any]
    session_context: dict[str, Any]
    structure_context: dict[str, Any]
    options_context: dict[str, Any]
    news_context: dict[str, Any]
    historical_context: dict[str, Any]
    memory_references: list[str] = []
    failure_memory_references: list[str] = []
    market_dna_references: list[str] = []
    supporting_evidence: list[str]
    negative_evidence: list[str]
    conflicts: list[str]
    warnings: list[str]
    fresh_until: datetime

    @model_validator(mode="after")
    def validate_negative_evidence(self) -> "MarketContext":
        if self.certification_state in {
            CertificationState.CERTIFIED,
            CertificationState.CERTIFIED_WITH_WARNINGS,
        } and not self.negative_evidence:
            raise ValueError(
                "Certified MarketContext requires negative evidence or an explicit no-negative-evidence marker."
            )
        return self


class DirectionalBias(str, Enum):
    BULLISH = "BULLISH"
    BEARISH = "BEARISH"
    NEUTRAL = "NEUTRAL"
    MIXED = "MIXED"
    UNKNOWN = "UNKNOWN"


class InstitutionalAssessment(StrictModel):
    institutional_assessment_id: str
    instrument: Literal["NQ", "GC"]
    contract_id: str
    event_time: datetime
    assessment_version: str
    certification_state: CertificationState
    overall_confidence: float = Field(ge=0, le=1)
    directional_bias: DirectionalBias
    bias_strength: float = Field(ge=0, le=1)
    structural_assessment: dict[str, Any]
    liquidity_assessment: dict[str, Any]
    order_flow_assessment: dict[str, Any]
    volatility_assessment: dict[str, Any]
    options_assessment: dict[str, Any]
    news_assessment: dict[str, Any]
    historical_assessment: dict[str, Any]
    failure_risk_assessment: dict[str, Any]
    data_trust_assessment: dict[str, Any]
    supporting_evidence: list[str]
    negative_evidence: list[str]
    conflicts: list[str]
    unresolved_conflicts: list[str]
    missing_capabilities: list[str]
    warnings: list[str]
    fresh_until: datetime
    source_artifact_ids: list[str]

    @model_validator(mode="after")
    def validate_assessment(self) -> "InstitutionalAssessment":
        if self.certification_state in {
            CertificationState.CERTIFIED,
            CertificationState.CERTIFIED_WITH_WARNINGS,
        }:
            if not self.supporting_evidence:
                raise ValueError("Certified assessment requires supporting evidence.")
            if not self.negative_evidence:
                raise ValueError("Certified assessment requires negative evidence.")
            if self.unresolved_conflicts:
                raise ValueError(
                    "Certified assessment cannot contain unresolved critical conflicts."
                )
        return self
