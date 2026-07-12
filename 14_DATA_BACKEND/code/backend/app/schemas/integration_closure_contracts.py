"""Stage 16 integration-closure contracts."""

from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class DependencyClass(str, Enum):
    HARD_REQUIRED = "HARD_REQUIRED"
    SOFT_REQUIRED = "SOFT_REQUIRED"
    OPTIONAL = "OPTIONAL"
    FALLBACK = "FALLBACK"
    SHADOW = "SHADOW"
    RESEARCH_ONLY = "RESEARCH_ONLY"


class CanonicalEventEnvelope(StrictModel):
    event_id: str
    event_type: str
    event_version: int = Field(ge=1)
    aggregate_type: str
    aggregate_id: str
    sequence_number: int = Field(ge=0)
    occurred_at: datetime
    recorded_at: datetime
    producer: str
    schema_version: str
    correlation_id: str
    causation_id: str | None = None
    idempotency_key: str
    environment: str
    market: str | None = None
    instrument: str | None = None
    user_scope: str | None = None
    payload_reference: str | None = None
    payload_checksum: str
    classification: str
    retention_class: str

    @model_validator(mode="after")
    def validate_times(self) -> "CanonicalEventEnvelope":
        if self.recorded_at < self.occurred_at:
            raise ValueError("recorded_at cannot precede occurred_at")
        return self


class ServiceDependency(StrictModel):
    service_id: str
    dependency_class: DependencyClass
    capability: str
    minimum_health: str
    required: bool


class ServiceDefinition(StrictModel):
    service_id: str
    name: str
    bounded_context: str
    owned_aggregates: list[str]
    consumed_events: list[str]
    published_events: list[str]
    dependencies: list[ServiceDependency]
    data_stores: list[str]
    security_scope: list[str]
    health_checks: list[str]
    deployment_unit: str
    owner: str
    version: str

    @model_validator(mode="after")
    def validate_ownership(self) -> "ServiceDefinition":
        if not self.owned_aggregates:
            raise ValueError("service must own at least one aggregate")
        return self


class PageContract(StrictModel):
    page_id: str
    title: str
    route: str
    required_permissions: list[str]
    required_capabilities: list[str]
    primary_data_contracts: list[str]
    realtime_topics: list[str]
    states: dict[str, Any]
    actions: list[dict[str, Any]]
    accessibility_requirements: list[str]
    audit_events: list[str]

    @model_validator(mode="after")
    def validate_route(self) -> "PageContract":
        if not self.route.startswith("/"):
            raise ValueError("page route must start with /")
        return self


class DomainReadinessResult(StrictModel):
    domain: str
    required: bool
    state: str
    score: Decimal = Field(ge=0, le=100)
    hard_failures: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)


class SystemReadinessReport(StrictModel):
    readiness_report_id: str
    environment: str
    release_id: str
    domain_results: list[DomainReadinessResult]
    hard_failures: list[str]
    warnings: list[str]
    readiness_state: str
    generated_at: datetime
    expires_at: datetime

    @model_validator(mode="after")
    def validate_readiness(self) -> "SystemReadinessReport":
        if self.expires_at <= self.generated_at:
            raise ValueError("readiness report must expire after generation")
        any_required_failure = any(
            item.required and (item.hard_failures or item.state in {"BLOCKED", "FAILED", "UNKNOWN"})
            for item in self.domain_results
        )
        if (self.hard_failures or any_required_failure) and self.readiness_state == "READY":
            raise ValueError("hard failure cannot be READY")
        return self
