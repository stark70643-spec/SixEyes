"""Strategy, Campaign, Genome, Vault, and Genome Deck contracts.

Architecture-stage code only.
"""

from datetime import datetime
from enum import Enum
import re
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


CAMPAIGN_PATTERN = re.compile(r"^#CAMP-[0-9]{2,}$")
GENOME_PATTERN = re.compile(r"^#[A-Z0-9]{3,}$")
GENERATION_PATTERN = re.compile(r"^GEN-[0-9]{2,}$")


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class CampaignState(str, Enum):
    DRAFT = "DRAFT"
    CONFIGURED = "CONFIGURED"
    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    PAUSED = "PAUSED"
    COMPLETED = "COMPLETED"
    COMPLETED_WITH_WARNINGS = "COMPLETED_WITH_WARNINGS"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    QUARANTINED = "QUARANTINED"
    ARCHIVED = "ARCHIVED"


class GenomeStatus(str, Enum):
    CREATED = "CREATED"
    QUEUED = "QUEUED"
    EVALUATING = "EVALUATING"
    EVALUATED = "EVALUATED"
    INVALID = "INVALID"
    SURVIVOR = "SURVIVOR"
    ELITE = "ELITE"
    VAULT_CANDIDATE = "VAULT_CANDIDATE"
    REJECTED = "REJECTED"
    RETIRED = "RETIRED"
    QUARANTINED = "QUARANTINED"
    ARCHIVED = "ARCHIVED"


class ResearchCampaign(StrictModel):
    campaign_id: str
    name: str
    research_question: str
    hypothesis: str
    instrument_scope: list[Literal["NQ", "GC"]]
    strategy_families: list[str]
    dataset_ids: list[str]
    population_size: int = Field(ge=1)
    generation_limit: int = Field(ge=1)
    compute_budget: dict[str, Any]
    random_seed: int
    mutation_policy: dict[str, Any]
    crossover_policy: dict[str, Any]
    selection_policy: dict[str, Any]
    fitness_specification: dict[str, Any]
    validation_plan: dict[str, Any]
    stop_conditions: list[dict[str, Any]]
    owner: str
    state: CampaignState
    created_at: datetime

    @field_validator("campaign_id")
    @classmethod
    def validate_campaign_id(cls, value: str) -> str:
        if not CAMPAIGN_PATTERN.fullmatch(value):
            raise ValueError("campaign_id must match #CAMP-01 format")
        return value


class StrategyGenome(StrictModel):
    genome_id: str
    campaign_id: str
    generation_id: str
    strategy_id: str
    strategy_version: str
    instrument_scope: list[Literal["NQ", "GC"]]
    genotype_schema_version: str
    genotype: dict[str, Any]
    parent_genome_ids: list[str]
    origin_type: Literal[
        "FOUNDING", "MUTATION", "CROSSOVER", "ELITE_COPY",
        "RESURRECTED", "HUMAN_DESIGNED", "AI_PROPOSED", "IMPORTED"
    ]
    mutation_operations: list[dict[str, Any]]
    crossover_operation: dict[str, Any] | None = None
    creation_seed: int
    created_at: datetime
    status: GenomeStatus

    @field_validator("genome_id")
    @classmethod
    def validate_genome_id(cls, value: str) -> str:
        if not GENOME_PATTERN.fullmatch(value):
            raise ValueError("genome_id must begin with # and contain at least 3 uppercase alphanumeric characters")
        return value

    @field_validator("campaign_id")
    @classmethod
    def validate_campaign_id(cls, value: str) -> str:
        if not CAMPAIGN_PATTERN.fullmatch(value):
            raise ValueError("campaign_id must match #CAMP-01 format")
        return value

    @field_validator("generation_id")
    @classmethod
    def validate_generation_id(cls, value: str) -> str:
        if not GENERATION_PATTERN.fullmatch(value):
            raise ValueError("generation_id must match GEN-01 format")
        return value

    @field_validator("parent_genome_ids")
    @classmethod
    def validate_parent_ids(cls, values: list[str]) -> list[str]:
        for value in values:
            if not GENOME_PATTERN.fullmatch(value):
                raise ValueError(f"invalid parent genome ID: {value}")
        return values

    @model_validator(mode="after")
    def validate_origin_parent_rules(self) -> "StrategyGenome":
        if self.origin_type == "FOUNDING" and self.parent_genome_ids:
            raise ValueError("FOUNDING genome cannot have parents")
        if self.origin_type == "MUTATION" and len(self.parent_genome_ids) != 1:
            raise ValueError("MUTATION genome requires exactly one parent")
        if self.origin_type == "CROSSOVER" and len(self.parent_genome_ids) < 2:
            raise ValueError("CROSSOVER genome requires at least two parents")
        return self


class FitnessComponent(StrictModel):
    metric: str
    raw_value: float | None
    normalized_value: float | None
    weight: float
    hard_gate_passed: bool
    penalty: float = 0.0
    warnings: list[str] = []


class FitnessReport(StrictModel):
    fitness_report_id: str
    genome_id: str
    fitness_spec_id: str
    fitness_spec_version: str
    components: list[FitnessComponent]
    hard_gates_passed: bool
    composite_score: float | None
    pareto_front: int | None = Field(default=None, ge=0)
    diversity_score: float | None = Field(default=None, ge=0, le=1)
    quality_state: str
    warnings: list[str]
    created_at: datetime

    @model_validator(mode="after")
    def validate_composite(self) -> "FitnessReport":
        if not self.hard_gates_passed and self.composite_score is not None:
            raise ValueError("composite_score must be null when hard gates fail")
        return self


class GenomeDeckNode(StrictModel):
    node_id: str
    strategy_id: str
    strategy_version: str
    genome_id: str
    campaign_id: str
    generation_id: str
    instrument_scope: list[Literal["NQ", "GC"]]
    strategy_family: str
    lifecycle_status: str
    vault_status: str
    health_state: str
    survivability_state: str
    edge_decay_state: str
    confidence: float = Field(ge=0, le=1)
    fitness_score: float
    x: float
    y: float
    z: float
    radius: float = Field(gt=0)
    cluster_id: str
    orbit_id: str | None = None
    labels: list[str]
    warnings: list[str]
    updated_at: datetime
