"""Provider, capability, health, and routing contracts.

Architecture-stage code only.
"""

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Availability(str, Enum):
    AVAILABLE = "AVAILABLE"
    NOT_AVAILABLE = "NOT_AVAILABLE"
    PLAN_DEPENDENT = "PLAN_DEPENDENT"
    ENTITLEMENT_REQUIRED = "ENTITLEMENT_REQUIRED"
    API_REQUIRED = "API_REQUIRED"
    UNVERIFIED = "UNVERIFIED"
    DEGRADED = "DEGRADED"
    DISABLED = "DISABLED"


class VerificationStatus(str, Enum):
    VERIFIED = "VERIFIED"
    PROVIDER_DOCUMENTED = "PROVIDER_DOCUMENTED"
    INVOICE_BASED = "INVOICE_BASED"
    USER_CONFIRMED = "USER_CONFIRMED"
    ESTIMATED = "ESTIMATED"
    QUOTE_REQUIRED = "QUOTE_REQUIRED"
    UNKNOWN = "UNKNOWN"
    OUTDATED = "OUTDATED"


class HealthState(str, Enum):
    HEALTHY = "HEALTHY"
    WARNING = "WARNING"
    DEGRADED = "DEGRADED"
    STALE = "STALE"
    CRITICAL = "CRITICAL"
    FAILED = "FAILED"
    DISABLED = "DISABLED"
    UNKNOWN = "UNKNOWN"


class CapabilityRecord(StrictModel):
    capability_id: str
    owner_id: str
    capability_type: str
    markets: list[str] = []
    instruments: list[str] = []
    data_types: list[str] = []
    availability: Availability
    verification_status: VerificationStatus
    storage_rights: str = "UNKNOWN"
    export_rights: str = "UNKNOWN"
    research_rights: str = "UNKNOWN"
    retention_rights: str = "UNKNOWN"
    verified_at: datetime | None = None


class HealthSnapshot(StrictModel):
    component_id: str
    component_type: str
    state: HealthState
    observed_at: datetime
    last_success_at: datetime | None = None
    latency_ms: float | None = Field(default=None, ge=0)
    error_rate: float = Field(default=0, ge=0, le=1)
    reconnect_count: int = Field(default=0, ge=0)
    data_freshness_seconds: float | None = Field(default=None, ge=0)
    sequence_gap_count: int = Field(default=0, ge=0)
    quota_remaining: float | None = Field(default=None, ge=0)
    entitlement_state: str = "UNKNOWN"
    authentication_state: str = "UNKNOWN"
    capabilities_affected: list[str] = []
    markets_affected: list[str] = []
    recommended_runtime_state: str = "HEALTHY"
    human_readable_reason: str = ""
