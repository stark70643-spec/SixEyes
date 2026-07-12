"""Architecture-stage Historical Data Management contract tests."""

from datetime import UTC, datetime, timedelta

import pytest
from pydantic import ValidationError

from app.schemas.historical_contracts import (
    DataQualityReport,
    DatasetReadiness,
    HistoricalDataset,
    QualityState,
    SourceClass,
)


def _dataset(
    *,
    quality_state: QualityState = QualityState.PASS,
    readiness: DatasetReadiness = DatasetReadiness.READY,
) -> HistoricalDataset:
    now = datetime.now(UTC)
    return HistoricalDataset(
        dataset_id="DS-001",
        name="NQ trades",
        source_class=SourceClass.SIXEYES_LIVE_CAPTURED,
        instrument="NQ",
        contract="NQU6",
        data_type="TRADES",
        start_time=now - timedelta(hours=1),
        end_time=now,
        record_count=100,
        partition_count=1,
        schema_version="v1",
        quality_score=100,
        quality_state=quality_state,
        checksum="abc",
        storage_uri="file:///data/nq",
        license_classification="INTERNAL_RESEARCH",
        retention_policy="KEEP",
        readiness_state=readiness,
        created_at=now,
        updated_at=now,
    )


def test_failed_quality_cannot_be_ready() -> None:
    with pytest.raises(ValidationError):
        _dataset(
            quality_state=QualityState.FAIL,
            readiness=DatasetReadiness.READY,
        )


def test_dataset_end_must_follow_start() -> None:
    now = datetime.now(UTC)
    with pytest.raises(ValidationError):
        HistoricalDataset(
            dataset_id="DS-002",
            name="Invalid",
            source_class=SourceClass.SIXEYES_DERIVED,
            instrument="GC",
            data_type="BARS",
            start_time=now,
            end_time=now,
            record_count=0,
            partition_count=0,
            schema_version="v1",
            quality_score=0,
            quality_state=QualityState.UNKNOWN,
            checksum="none",
            storage_uri="file:///invalid",
            license_classification="INTERNAL_RESEARCH",
            retention_policy="KEEP",
            readiness_state=DatasetReadiness.NOT_READY,
            created_at=now,
            updated_at=now,
        )


def test_critical_failure_requires_fail_state() -> None:
    with pytest.raises(ValidationError):
        DataQualityReport(
            quality_report_id="QR-001",
            dataset_id="DS-001",
            quality_score=50,
            quality_state=QualityState.PASS_WITH_WARNINGS,
            critical_failure=True,
            checks=[],
            created_at=datetime.now(UTC),
        )
