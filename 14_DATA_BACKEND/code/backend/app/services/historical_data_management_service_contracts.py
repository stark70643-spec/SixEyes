"""Historical Data Management v2 service interfaces."""

from __future__ import annotations

from typing import Protocol

from app.schemas.historical_data_management_contracts import (
    CaptureCheckpoint,
    CompactionJob,
    DataQualityReportV2,
    HistoricalDatasetManifest,
    HistoricalPartitionManifest,
    ReplayBundle,
)


class DatasetManifestRepository(Protocol):
    async def register(self, manifest: HistoricalDatasetManifest) -> None:
        ...

    async def get(self, manifest_id: str) -> HistoricalDatasetManifest:
        ...


class PartitionManifestRepository(Protocol):
    async def add(self, partition: HistoricalPartitionManifest) -> None:
        ...

    async def list_for_dataset(
        self,
        dataset_id: str,
    ) -> list[HistoricalPartitionManifest]:
        ...


class CaptureCheckpointRepository(Protocol):
    async def save(self, checkpoint: CaptureCheckpoint) -> None:
        ...

    async def latest(
        self,
        source_id: str,
        capability_id: str,
    ) -> CaptureCheckpoint | None:
        ...


class HistoricalQualityService(Protocol):
    async def evaluate(self, dataset_id: str) -> DataQualityReportV2:
        ...


class HistoricalCompactionService(Protocol):
    async def run(self, job: CompactionJob) -> CompactionJob:
        ...


class ReplayBundleService(Protocol):
    async def create(self, request_id: str) -> ReplayBundle:
        ...
