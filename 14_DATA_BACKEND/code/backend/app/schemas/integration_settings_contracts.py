"""Integration, AI Model, Credential, Routing, and Recommendation contracts.

Architecture-stage code only.
"""

from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class ComponentStatus(str, Enum):
    DISCOVERED = "DISCOVERED"
    UNVERIFIED = "UNVERIFIED"
    REVIEWING = "REVIEWING"
    UNCONFIGURED = "UNCONFIGURED"
    CREDENTIAL_MISSING = "CREDENTIAL_MISSING"
    CONFIGURED = "CONFIGURED"
    ACTIVE = "ACTIVE"
    DEGRADED = "DEGRADED"
    RATE_LIMITED = "RATE_LIMITED"
    PAUSED = "PAUSED"
    BLOCKED = "BLOCKED"
    DISABLED = "DISABLED"
    REVOKED = "REVOKED"
    ARCHIVED = "ARCHIVED"
    UNKNOWN = "UNKNOWN"


class CredentialStatus(str, Enum):
    PENDING = "PENDING"
    ACTIVE = "ACTIVE"
    VALID = "VALID"
    INVALID = "INVALID"
    EXPIRED = "EXPIRED"
    ROTATION_REQUIRED = "ROTATION_REQUIRED"
    REVOKED = "REVOKED"
    DELETED = "DELETED"
    UNKNOWN = "UNKNOWN"


class Capability(StrictModel):
    capability_id: str
    name: str
    family: str
    description: str
    criticality: str
    required_for_domains: list[str]
    input_contract: str
    output_contract: str
    freshness_policy: dict[str, Any]
    latency_class: str
    storage_requirements: dict[str, Any]
    licensing_requirements: dict[str, Any]
    privacy_class: str
    degraded_mode_policy: dict[str, Any]
    fallback_allowed: bool
    verification_tests: list[str]
    schema_version: str


class CredentialMetadata(StrictModel):
    credential_reference: str
    owner_scope: str
    provider_or_model: str
    credential_type: str
    secret_field_names: list[str]
    status: CredentialStatus
    created_at: datetime
    rotated_at: datetime | None = None
    expires_at: datetime | None = None
    last_validated_at: datetime | None = None
    validation_state: str
    allowed_capabilities: list[str]
    allowed_environments: list[str]
    metadata: dict[str, Any] = Field(default_factory=dict)

    @model_validator(mode="after")
    def validate_expiry(self) -> "CredentialMetadata":
        if self.expires_at is not None and self.expires_at <= self.created_at:
            raise ValueError("credential expiry must follow creation")
        if self.status == CredentialStatus.VALID and self.last_validated_at is None:
            raise ValueError("VALID credential requires last_validated_at")
        return self


class PluginInstance(StrictModel):
    plugin_instance_id: str
    plugin_definition_id: str
    display_name: str
    environment: str
    status: ComponentStatus
    credential_reference: str | None = None
    configuration_reference: str
    capability_statuses: list[dict[str, Any]]
    health_state: str
    entitlement_state: str
    licensing_state: str
    cost_state: str
    activated_at: datetime | None = None
    last_verified_at: datetime
    warnings: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_active(self) -> "PluginInstance":
        if self.status == ComponentStatus.ACTIVE:
            if self.health_state not in {"HEALTHY", "DEGRADED"}:
                raise ValueError("ACTIVE plugin requires acceptable health")
            if self.entitlement_state != "VALID":
                raise ValueError("ACTIVE plugin requires valid entitlement")
            if self.licensing_state != "VALID":
                raise ValueError("ACTIVE plugin requires valid licensing")
        return self


class AIModelProfile(StrictModel):
    model_profile_id: str
    provider: str
    model_family: str
    model_name: str
    model_version: str
    deployment_type: str
    capabilities: list[str]
    status: ComponentStatus
    credential_schema_id: str
    credential_reference: str | None = None
    endpoint_reference: str | None = None
    structured_output_support: bool
    tool_support: bool
    context_limit: int | None = Field(default=None, ge=1)
    output_limit: int | None = Field(default=None, ge=1)
    rate_limits: dict[str, Any]
    privacy_policy: dict[str, Any]
    retention_policy: dict[str, Any]
    training_use_policy: dict[str, Any]
    latency_class: str
    cost_metadata: dict[str, Any]
    free_tier_metadata: dict[str, Any]
    pros: list[dict[str, Any]]
    cons: list[dict[str, Any]]
    limitations: list[dict[str, Any]]
    health_checks: list[str]
    verification_status: str
    source_references: list[str]


class CapabilityRoute(StrictModel):
    route_id: str
    capability_id: str
    market: str
    instrument: str | None = None
    environment: str
    route_type: str
    plugin_instance_id: str
    status: str
    selection_policy_id: str
    requirements: dict[str, Any]
    health_state: str
    entitlement_state: str
    licensing_state: str
    credential_state: str
    confidence_ceiling: Decimal | None = Field(default=None, ge=0, le=100)
    last_verified_at: datetime

    @model_validator(mode="after")
    def validate_active_route(self) -> "CapabilityRoute":
        if self.status == "ACTIVE":
            if self.health_state not in {"HEALTHY", "DEGRADED"}:
                raise ValueError("active route requires acceptable health")
            if self.entitlement_state != "VALID":
                raise ValueError("active route requires entitlement")
            if self.licensing_state != "VALID":
                raise ValueError("active route requires licensing")
            if self.credential_state not in {"NOT_REQUIRED", "VALID"}:
                raise ValueError("active route requires credential")
        return self


class IntegrationRecommendation(StrictModel):
    recommendation_id: str
    recommendation_type: str
    target_capability_or_role: str
    current_state: dict[str, Any]
    recommended_option_ids: list[str]
    ranking: list[dict[str, Any]]
    deterministic_reasons: list[str]
    ai_summary: str | None = None
    benefits: list[str]
    drawbacks: list[str]
    cost_impact: dict[str, Any]
    license_impact: dict[str, Any]
    security_impact: dict[str, Any]
    migration_impact: dict[str, Any]
    unknowns: list[str]
    confidence: Decimal = Field(ge=0, le=1)
    model_route_id: str | None = None
    status: str
    created_at: datetime
    expires_at: datetime

    @model_validator(mode="after")
    def validate_recommendation(self) -> "IntegrationRecommendation":
        if self.expires_at <= self.created_at:
            raise ValueError("recommendation must expire after creation")
        if self.ai_summary is not None and self.model_route_id is None:
            raise ValueError("AI summary requires model route reference")
        return self
