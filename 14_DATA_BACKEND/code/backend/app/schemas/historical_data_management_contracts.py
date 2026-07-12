"""Historical Data Management v2 contracts.

Architecture-stage code only.
"""

from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class DataLayer(str, Enum):
    RAW = "RAW"
    NORMALIZED = "NORMALIZED"
    VALIDATED = "VALIDATED"
    DERIVED = "DERIVED"
    COMPILED = "COMPILED"
    REPLAY_BUNDLE = "REPLAY_BUNDLE"


class ReadinessState(str, Enum):
    DRAFT = "DRAFT"
    INGESTING = "INGESTING"
    NORMALIZING = "NORMALIZING"
    VALIDATING = "VALIDATING"
    QUALITY_REVIEW = "QUALITY_REVIEW"
    REPAIR_REQUIRED = "REPAIR_REQUIRED"
    COMPILING = "COMPILING"
    READY = "READY"
    READY_WITH_WARNINGS = "READY_WITH_WARNINGS"
    RESTRICTED = "RESTRICTED"
    FAILED = "FAILED"
    ARCHIVED = "ARCHIVED"
    DELETION_REQUIRED = "DELETION_REQUIRED"


class QualityState(str, Enum):
    PASS = "PASS"
    PASS_WITH_WARNINGS = "PASS_WITH_WARNINGS"
    FAIL = "FAIL"
    UNKNOWN = "UNKNOWN"


class PartitionState(str, Enum):
    OPEN = "OPEN"
    CHECKPOINTED = "CHECKPOINTED"
    CLOSING = "CLOSING"
    SEALED = "SEALED"
    QUARANTINED = "QUARANTINED"
    SUPERSEDED = "SUPERSEDED"
    ARCHIVED = "ARCHIVED"
    DELETION_REQUIRED = "DELETION_REQUIRED"


class HistoricalPartitionManifest(StrictModel):
    partition_id: str
    dataset_id: str
    layer: DataLayer
    partition_keys: dict[str, str]
    start_time: datetime
    end_time: datetime
    record_count: int = Field(ge=0)
    byte_count: int = Field(ge=0)
    storage_uri: str
    content_checksum: str
    schema_version: str
    writer_version: str
    sequence_start: int | None = None
    sequence_end: int | None = None
    state: PartitionState
    warnings: list[str] = Field(default_factory=list)
    created_at: datetime

    @model_validator(mode="after")
    def validate_partition(self) -> "HistoricalPartitionManifest":
        if self.end_time <= self.start_time:
            raise ValueError("partition end must follow start")
        if self.state == PartitionState.SEALED and not self.content_checksum:
            raise ValueError("sealed partition requires checksum")
        if (
            self.sequence_start is not None
            and self.sequence_end is not None
            and self.sequence_end < self.sequence_start
        ):
            raise ValueError("sequence end cannot precede start")
        return self


class HistoricalDatasetManifest(StrictModel):
    manifest_id: str
    dataset_id: str
    dataset_version: str
    dataset_family: str
    layer: DataLayer
    source_class: str
    provider_ids: list[str] = Field(default_factory=list)
    instrument: Literal["NQ", "GC"]
    contracts: list[str]
    continuous_symbol: str | None = None
    data_type: str
    timeframe: str | None = None
    start_time: datetime
    end_time: datetime
    partition_ids: list[str]
    partition_checksums: dict[str, str]
    dataset_checksum: str
    schema_version: str
    adapter_versions: list[str] = Field(default_factory=list)
    compiler_versions: list[str] = Field(default_factory=list)
    formula_versions: list[str] = Field(default_factory=list)
    roll_policy_version: str | None = None
    calendar_version: str | None = None
    quality_report_id: str
    quality_state: QualityState
    critical_quality_failure: bool
    rights_profile_id: str
    retention_policy_id: str
    readiness_state: ReadinessState
    lineage_manifest_id: str
    warnings: list[str] = Field(default_factory=list)
    created_at: datetime

    @model_validator(mode="after")
    def validate_manifest(self) -> "HistoricalDatasetManifest":
        if self.end_time <= self.start_time:
            raise ValueError("dataset end must follow start")
        if set(self.partition_ids) != set(self.partition_checksums):
            raise ValueError("partition IDs and checksum keys must match")
        if self.critical_quality_failure and self.readiness_state in {
            ReadinessState.READY,
            ReadinessState.READY_WITH_WARNINGS,
        }:
            raise ValueError("critical quality failure cannot be ready")
        if self.layer == DataLayer.RAW and self.compiler_versions:
            raise ValueError("RAW dataset cannot declare compiler versions")
        if self.continuous_symbol and not self.roll_policy_version:
            raise ValueError("continuous dataset requires roll policy")
        return self


class QualityCheck(StrictModel):
    check_id: str
    dimension: str
    result: Literal["PASS", "WARNING", "FAIL", "NOT_APPLICABLE", "UNKNOWN"]
    severity: str
    message: str
    affected_start: datetime | None = None
    affected_end: datetime | None = None


class DataQualityReportV2(StrictModel):
    quality_report_id: str
    dataset_id: str
    methodology_version: str
    quality_score: Decimal = Field(ge=0, le=100)
    quality_state: QualityState
    critical_failure: bool
    checks: list[QualityCheck]
    gap_records: list[dict[str, Any]] = Field(default_factory=list)
    duplicate_records: list[dict[str, Any]] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    created_at: datetime

    @model_validator(mode="after")
    def validate_quality(self) -> "DataQualityReportV2":
        critical_checks = [
            check for check in self.checks
            if check.result == "FAIL" and check.severity == "CRITICAL"
        ]
        if (self.critical_failure or critical_checks) and self.quality_state != QualityState.FAIL:
            raise ValueError("critical failure requires FAIL quality state")
        return self


class CaptureCheckpoint(StrictModel):
    checkpoint_id: str
    source_id: str
    capability_id: str
    partition_id: str
    last_source_sequence: int | None = None
    last_source_timestamp: datetime | None = None
    last_capture_event_id: str
    queue_watermark: int = Field(ge=0)
    writer_version: str
    created_at: datetime


class CompactionJob(StrictModel):
    compaction_job_id: str
    dataset_id: str
    input_partition_ids: list[str]
    output_partition_id: str
    ordering_policy: str
    deduplication_policy: str
    state: str
    expected_record_count: int = Field(ge=0)
    actual_record_count: int = Field(ge=0)
    input_checksum: str
    output_checksum: str
    warnings: list[str] = Field(default_factory=list)
    created_at: datetime
    completed_at: datetime | None = None

    @model_validator(mode="after")
    def validate_compaction(self) -> "CompactionJob":
        if not self.input_partition_ids:
            raise ValueError("compaction requires input partitions")
        if self.state == "COMPLETED":
            if self.actual_record_count != self.expected_record_count:
                raise ValueError("completed compaction record count mismatch")
            if not self.output_checksum:
                raise ValueError("completed compaction requires checksum")
        return self


class ReplayBundle(StrictModel):
    replay_bundle_id: str
    instrument: Literal["NQ", "GC"]
    contracts: list[str]
    start_time: datetime
    end_time: datetime
    clock_mode: Literal["REAL_TIME", "ACCELERATED", "STEP", "EVENT_DRIVEN"]
    dataset_manifest_ids: list[str]
    reference_dataset_ids: list[str] = Field(default_factory=list)
    policy_versions: dict[str, str]
    schema_versions: list[str]
    adapter_versions: list[str]
    compiler_versions: list[str]
    formula_versions: list[str]
    roll_policy_version: str | None = None
    calendar_version: str | None = None
    model_response_fixture_ids: list[str] = Field(default_factory=list)
    source_health_dataset_ids: list[str] = Field(default_factory=list)
    quality_report_ids: list[str]
    ordering_policy: str
    rights_profile_ids: list[str]
    warnings: list[str] = Field(default_factory=list)
    bundle_checksum: str
    created_at: datetime

    @model_validator(mode="after")
    def validate_replay(self) -> "ReplayBundle":
        if self.end_time <= self.start_time:
            raise ValueError("replay end must follow start")
        if not self.dataset_manifest_ids:
            raise ValueError("replay requires datasets")
        if not self.contracts:
            raise ValueError("replay requires actual contracts")
        return self
