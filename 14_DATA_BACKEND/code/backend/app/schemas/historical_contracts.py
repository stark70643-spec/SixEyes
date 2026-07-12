"""Historical Data Management contracts.

Architecture-stage code only.
"""

from datetime import datetime
from enum import Enum
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class SourceClass(str, Enum):
    PROVIDER_HISTORICAL = "PROVIDER_HISTORICAL"
    SIXEYES_LIVE_CAPTURED = "SIXEYES_LIVE_CAPTURED"
    SIXEYES_DERIVED = "SIXEYES_DERIVED"


class DatasetReadiness(str, Enum):
    READY = "READY"
    READY_WITH_WARNINGS = "READY_WITH_WARNINGS"
    RESTRICTED = "RESTRICTED"
    NOT_READY = "NOT_READY"
    FAILED = "FAILED"


class QualityState(str, Enum):
    PASS = "PASS"
    PASS_WITH_WARNINGS = "PASS_WITH_WARNINGS"
    FAIL = "FAIL"
    UNKNOWN = "UNKNOWN"


class HistoricalDataset(StrictModel):
    dataset_id: str
    name: str
    source_class: SourceClass
    provider_id: str | None = None
    instrument: Literal["NQ", "GC"]
    contract: str | None = None
    data_type: str
    timeframe: str | None = None
    start_time: datetime
    end_time: datetime
    timezone: str = "UTC"
    record_count: int = Field(ge=0)
    partition_count: int = Field(ge=0)
    schema_version: str
    adapter_version: str | None = None
    compiler_version: str | None = None
    formula_versions: list[str] = []
    roll_policy_version: str | None = None
    quality_score: float = Field(ge=0, le=100)
    quality_state: QualityState
    gap_count: int = Field(default=0, ge=0)
    duplicate_count: int = Field(default=0, ge=0)
    checksum: str
    storage_uri: str
    license_classification: str
    retention_policy: str
    readiness_state: DatasetReadiness
    created_at: datetime
    updated_at: datetime
    supersedes_dataset_id: str | None = None

    @model_validator(mode="after")
    def validate_readiness(self) -> "HistoricalDataset":
        if self.quality_state == QualityState.FAIL and self.readiness_state in {
            DatasetReadiness.READY,
            DatasetReadiness.READY_WITH_WARNINGS,
        }:
            raise ValueError("Failed-quality dataset cannot be ready.")
        if self.end_time <= self.start_time:
            raise ValueError("end_time must be after start_time.")
        return self


class CaptureEvent(StrictModel):
    capture_event_id: str
    source_event_id: str | None = None
    source_class: SourceClass
    provider_id: str | None = None
    plugin_id: str | None = None
    data_type: str
    instrument: Literal["NQ", "GC"]
    contract: str | None = None
    exchange_timestamp: datetime | None = None
    provider_timestamp: datetime | None = None
    ingestion_timestamp: datetime
    capture_timestamp: datetime
    sequence_number: int | None = None
    schema_version: str
    adapter_version: str | None = None
    payload: dict[str, Any]
    license_classification: str
    correlation_id: str | None = None


class QualityCheck(StrictModel):
    check_name: str
    result: Literal["PASS", "WARNING", "FAIL", "NOT_APPLICABLE"]
    severity: str
    message: str = ""
    affected_start: datetime | None = None
    affected_end: datetime | None = None


class DataQualityReport(StrictModel):
    quality_report_id: str
    dataset_id: str
    quality_score: float = Field(ge=0, le=100)
    quality_state: QualityState
    critical_failure: bool
    checks: list[QualityCheck]
    created_at: datetime

    @model_validator(mode="after")
    def validate_critical_failure(self) -> "DataQualityReport":
        if self.critical_failure and self.quality_state != QualityState.FAIL:
            raise ValueError("critical_failure requires FAIL quality_state.")
        return self
