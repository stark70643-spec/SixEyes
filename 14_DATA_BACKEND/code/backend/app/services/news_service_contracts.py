"""News Intelligence service interfaces.

Architecture-stage code only.
"""

from __future__ import annotations

from typing import Protocol

from app.schemas.news_intelligence_contracts import (
    MarketRelevance,
    NewsCluster,
    NewsRiskAssessment,
    NormalizedNewsEvent,
    RawNewsItem,
)


class RawNewsRepository(Protocol):
    async def add(self, item: RawNewsItem) -> None:
        ...

    async def get(self, raw_item_id: str) -> RawNewsItem:
        ...


class NewsNormalizer(Protocol):
    async def normalize(self, item: RawNewsItem) -> NormalizedNewsEvent:
        ...


class NewsClusterService(Protocol):
    async def cluster(self, event: NormalizedNewsEvent) -> NewsCluster:
        ...


class MarketRelevanceService(Protocol):
    async def calculate(
        self,
        cluster: NewsCluster,
        instrument: str,
    ) -> MarketRelevance:
        ...


class NewsRiskService(Protocol):
    async def assess(
        self,
        cluster: NewsCluster,
        relevance: MarketRelevance,
    ) -> NewsRiskAssessment:
        ...
