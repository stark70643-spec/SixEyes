"""Historical service interfaces.

Architecture-stage code only.
"""

from __future__ import annotations

from typing import Protocol

from app.schemas.historical_contracts import (
    CaptureEvent,
    DataQualityReport,
    HistoricalDataset,
)


class HistoricalCatalog(Protocol):
    async def register(self, dataset: HistoricalDataset) -> None:
        ...

    async def get(self, dataset_id: str) -> HistoricalDataset:
        ...


class HistoricalCaptureWriter(Protocol):
    async def append(self, event: CaptureEvent) -> None:
        ...

    async def checkpoint(self) -> str:
        ...

    async def close_partition(self) -> str:
        ...


class DataQualityEvaluator(Protocol):
    async def evaluate(self, dataset: HistoricalDataset) -> DataQualityReport:
        ...


class HistoricalCompiler(Protocol):
    async def compile(self, source_dataset_ids: list[str], specification_id: str) -> HistoricalDataset:
        ...
