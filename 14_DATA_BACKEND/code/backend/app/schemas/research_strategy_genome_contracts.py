"""Research, Strategy, Genome, Campaign, and Genome Deck contracts.

Architecture-stage code only.
"""

from datetime import datetime
from decimal import Decimal
from enum import Enum
import re
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


GENOME_PATTERN = re.compile(r"^#[A-Za-z0-9]{3,}$")
CAMPAIGN_PATTERN = re.compile(r"^#CAMP-[0-9]{2,}$")
GENERATION_PATTERN = re.compile(r"^GEN-[0-9]{2,}$")


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class GenomeStatus(str, Enum):
    CREATED = "CREATED"
    ELIGIBLE = "ELIGIBLE"
    INVALID = "INVALID"
    TESTING = "TESTING"
    VALIDATED = "VALIDATED"
    PROMOTION_CANDIDATE = "PROMOTION_CANDIDATE"
    SHADOW = "SHADOW"
    LIMITED = "LIMITED"
    ACTIVE = "ACTIVE"
    DEGRADED = "DEGRADED"
    QUARANTINED = "QUARANTINED"
    DECAYED = "DECAYED"
    RETIRED = "RETIRED"
    ARCHIVED = "ARCHIVED"


class StrategySpecification(StrictModel):
    strategy_id: str
    name: str
    description: str
    market: str
    instruments: list[Literal["NQ", "GC"]]
    strategy_family: str
    setup_family: str
    thesis: str
    expected_edge: str
    time_horizon: str
    sessions: list[str]
    regime_requirements: dict[str, Any]
    required_capabilities: list[str]
    optional_capabilities: list[str] = Field(default_factory=list)
    entry_logic: dict[str, Any]
    stop_logic: dict[str, Any]
    target_logic: dict[str, Any]
    expiry_logic: dict[str, Any]
    invalidation_logic: dict[str, Any]
    position_sizing_interface: dict[str, Any]
    news_policy: dict[str, Any]
    options_policy: dict[str, Any]
    account_compatibility: dict[str, Any]
    feature_dependencies: list[str]
    parameter_schema: dict[str, Any]
    hard_constraints: list[str]
    known_failure_modes: list[str]
    research_status: str
    production_status: str
    owner: str
    version: str
    created_at: datetime

    @model_validator(mode="after")
    def validate_strategy(self) -> "StrategySpecification":
        if not self.thesis.strip():
            raise ValueError("Strategy thesis is required")
        if not self.required_capabilities:
            raise ValueError("required capabilities must be explicit")
        if not self.parameter_schema:
            raise ValueError("parameter schema is required")
        return self


class Genome(StrictModel):
    genome_id: str
    strategy_id: str
    strategy_version: str
    parent_genome_ids: list[str] = Field(default_factory=list)
    generation_id: str
    campaign_id: str
    parameters: dict[str, Any]
    feature_configuration: dict[str, Any]
    regime_filters: dict[str, Any]
    session_filters: dict[str, Any]
    news_configuration: dict[str, Any]
    options_configuration: dict[str, Any]
    risk_interface_configuration: dict[str, Any]
    mutation_metadata: dict[str, Any]
    crossover_metadata: dict[str, Any]
    creation_method: str
    seed: int
    code_version: str
    schema_version: str
    status: GenomeStatus
    created_at: datetime

    @model_validator(mode="after")
    def validate_identity(self) -> "Genome":
        if not GENOME_PATTERN.match(self.genome_id):
            raise ValueError("invalid Genome ID")
        if not CAMPAIGN_PATTERN.match(self.campaign_id):
            raise ValueError("invalid Campaign ID")
        if not GENERATION_PATTERN.match(self.generation_id):
            raise ValueError("invalid Generation ID")
        for parent in self.parent_genome_ids:
            if not GENOME_PATTERN.match(parent):
                raise ValueError("invalid parent Genome ID")
        if self.genome_id in self.parent_genome_ids:
            raise ValueError("Genome cannot parent itself")
        return self


class Campaign(StrictModel):
    campaign_id: str
    name: str
    hypothesis: str
    strategy_ids: list[str]
    dataset_manifest_ids: list[str]
    search_method: str
    search_space: dict[str, Any]
    population_policy: dict[str, Any]
    generation_policy: dict[str, Any]
    selection_policy: dict[str, Any]
    validation_policy: dict[str, Any]
    promotion_policy: dict[str, Any]
    stop_conditions: list[dict[str, Any]]
    compute_budget: dict[str, Any]
    failure_memory_policy: dict[str, Any]
    status: str
    owner: str
    created_at: datetime

    @model_validator(mode="after")
    def validate_campaign(self) -> "Campaign":
        if not CAMPAIGN_PATTERN.match(self.campaign_id):
            raise ValueError("invalid Campaign ID")
        if not self.strategy_ids:
            raise ValueError("Campaign requires Strategy")
        if not self.dataset_manifest_ids:
            raise ValueError("Campaign requires historical datasets")
        return self


class ValidationResult(StrictModel):
    validation_result_id: str
    genome_id: str
    backtest_run_ids: list[str]
    validation_stages: list[str]
    metrics: dict[str, Decimal]
    dimension_scores: dict[str, Decimal]
    hard_failures: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    aggregate_score: Decimal = Field(ge=0, le=100)
    confidence_ceiling: Decimal = Field(ge=0, le=100)
    status: str
    methodology_version: str
    created_at: datetime

    @model_validator(mode="after")
    def validate_result(self) -> "ValidationResult":
        if self.aggregate_score > self.confidence_ceiling:
            raise ValueError("aggregate score cannot exceed confidence ceiling")
        if self.hard_failures and self.status in {"PASS", "PASS_WITH_WARNINGS"}:
            raise ValueError("hard failure cannot pass")
        if not self.backtest_run_ids:
            raise ValueError("validation requires backtest runs")
        return self


class DecayAssessment(StrictModel):
    decay_assessment_id: str
    genome_id: str
    baseline_reference: str
    observation_reference: str
    dimension_results: dict[str, Decimal]
    decay_score: Decimal = Field(ge=0, le=100)
    survivability_score: Decimal = Field(ge=0, le=100)
    state: str
    recommended_action: str
    reason_codes: list[str]
    warnings: list[str] = Field(default_factory=list)
    methodology_version: str
    created_at: datetime
    expires_at: datetime

    @model_validator(mode="after")
    def validate_decay(self) -> "DecayAssessment":
        if self.expires_at <= self.created_at:
            raise ValueError("decay assessment must expire after creation")
        return self


class GenomeDeckNode(StrictModel):
    node_id: str
    strategy_id: str
    strategy_version: str
    genome_id: str
    instrument: Literal["NQ", "GC"]
    strategy_family: str
    setup_family: str
    production_status: str
    health_state: str
    decay_state: str
    validation_score: Decimal = Field(ge=0, le=100)
    survivability_score: Decimal = Field(ge=0, le=100)
    signal_statistics: dict[str, Any]
    category_ids: list[str]
    size_metric: str
    size_value: Decimal = Field(ge=0)
    position_method: str
    x: Decimal
    y: Decimal
    z: Decimal
    edge_ids: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    updated_at: datetime

    @model_validator(mode="after")
    def validate_genome(self) -> "GenomeDeckNode":
        if not GENOME_PATTERN.match(self.genome_id):
            raise ValueError("invalid Genome ID")
        return self


class GenomeDeckSnapshot(StrictModel):
    snapshot_id: str
    node_ids: list[str] = Field(max_length=1000)
    edge_ids: list[str]
    category_ids: list[str]
    layout_method: str
    layout_version: str
    filter_state: dict[str, Any]
    node_count: int = Field(ge=0, le=1000)
    active_strategy_count: int = Field(ge=0, le=1000)
    created_at: datetime

    @model_validator(mode="after")
    def validate_counts(self) -> "GenomeDeckSnapshot":
        if self.node_count != len(self.node_ids):
            raise ValueError("node count mismatch")
        if self.active_strategy_count > self.node_count:
            raise ValueError("active Strategy count cannot exceed node count")
        return self
