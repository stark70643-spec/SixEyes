"""Architecture-stage Historical Data Management v2 contract tests."""

from datetime import UTC, datetime, timedelta

import pytest
from pydantic import ValidationError

from app.schemas.historical_data_management_contracts import (
    CompactionJob,
    DataLayer,
    HistoricalDatasetManifest,
    HistoricalPartitionManifest,
    PartitionState,
    QualityState,
    ReadinessState,
)


def _now():
    return datetime.now(UTC)


def test_sealed_partition_requires_valid_interval() -> None:
    now = _now()
    with pytest.raises(ValidationError):
        HistoricalPartitionManifest(
            partition_id="P-1",
            dataset_id="D-1",
            layer=DataLayer.RAW,
            partition_keys={"date": "2026-01-01"},
            start_time=now,
            end_time=now,
            record_count=1,
            byte_count=10,
            storage_uri="file:///p",
            content_checksum="abc",
            schema_version="v1",
            writer_version="v1",
            state=PartitionState.SEALED,
            created_at=now,
        )


def test_manifest_partition_checksum_keys_must_match() -> None:
    now = _now()
    with pytest.raises(ValidationError):
        HistoricalDatasetManifest(
            manifest_id="M-1",
            dataset_id="D-1",
            dataset_version="v1",
            dataset_family="MARKET_DATA",
            layer=DataLayer.RAW,
            source_class="SIXEYES_LIVE_CAPTURED",
            instrument="NQ",
            contracts=["NQU6"],
            data_type="TRADES",
            start_time=now - timedelta(hours=1),
            end_time=now,
            partition_ids=["P-1"],
            partition_checksums={},
            dataset_checksum="x",
            schema_version="v1",
            quality_report_id="Q-1",
            quality_state=QualityState.PASS,
            critical_quality_failure=False,
            rights_profile_id="R-1",
            retention_policy_id="RET-1",
            readiness_state=ReadinessState.READY,
            lineage_manifest_id="L-1",
            created_at=now,
        )


def test_critical_quality_failure_cannot_be_ready() -> None:
    now = _now()
    with pytest.raises(ValidationError):
        HistoricalDatasetManifest(
            manifest_id="M-1",
            dataset_id="D-1",
            dataset_version="v1",
            dataset_family="MARKET_DATA",
            layer=DataLayer.VALIDATED,
            source_class="SIXEYES_LIVE_CAPTURED",
            instrument="GC",
            contracts=["GCZ6"],
            data_type="TRADES",
            start_time=now - timedelta(hours=1),
            end_time=now,
            partition_ids=["P-1"],
            partition_checksums={"P-1": "abc"},
            dataset_checksum="x",
            schema_version="v1",
            quality_report_id="Q-1",
            quality_state=QualityState.FAIL,
            critical_quality_failure=True,
            rights_profile_id="R-1",
            retention_policy_id="RET-1",
            readiness_state=ReadinessState.READY,
            lineage_manifest_id="L-1",
            created_at=now,
        )


def test_continuous_dataset_requires_roll_policy() -> None:
    now = _now()
    with pytest.raises(ValidationError):
        HistoricalDatasetManifest(
            manifest_id="M-1",
            dataset_id="D-1",
            dataset_version="v1",
            dataset_family="MARKET_DATA",
            layer=DataLayer.DERIVED,
            source_class="SIXEYES_DERIVED",
            instrument="NQ",
            contracts=["NQM6", "NQU6"],
            continuous_symbol="NQ_CONT",
            data_type="BARS",
            start_time=now - timedelta(days=1),
            end_time=now,
            partition_ids=["P-1"],
            partition_checksums={"P-1": "abc"},
            dataset_checksum="x",
            schema_version="v1",
            compiler_versions=["c1"],
            quality_report_id="Q-1",
            quality_state=QualityState.PASS,
            critical_quality_failure=False,
            rights_profile_id="R-1",
            retention_policy_id="RET-1",
            readiness_state=ReadinessState.READY,
            lineage_manifest_id="L-1",
            created_at=now,
        )


def test_completed_compaction_requires_same_record_count() -> None:
    now = _now()
    with pytest.raises(ValidationError):
        CompactionJob(
            compaction_job_id="C-1",
            dataset_id="D-1",
            input_partition_ids=["P-1", "P-2"],
            output_partition_id="P-3",
            ordering_policy="TIME",
            deduplication_policy="NONE",
            state="COMPLETED",
            expected_record_count=10,
            actual_record_count=9,
            input_checksum="a",
            output_checksum="b",
            created_at=now,
            completed_at=now,
        )
