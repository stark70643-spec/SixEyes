"""Research, Strategy, Genome, Campaign, and Genome Deck interfaces."""

from __future__ import annotations

from typing import Protocol

from app.schemas.research_strategy_genome_contracts import (
    Campaign,
    DecayAssessment,
    Genome,
    GenomeDeckNode,
    GenomeDeckSnapshot,
    StrategySpecification,
    ValidationResult,
)


class StrategyRegistry(Protocol):
    async def get(self, strategy_id: str, version: str) -> StrategySpecification:
        ...


class GenomeRepository(Protocol):
    async def add(self, genome: Genome) -> None:
        ...

    async def get(self, genome_id: str) -> Genome:
        ...


class CampaignService(Protocol):
    async def create(self, campaign: Campaign) -> None:
        ...


class ValidationService(Protocol):
    async def validate(self, genome_id: str) -> ValidationResult:
        ...


class DecayMonitoringService(Protocol):
    async def assess(self, genome_id: str) -> DecayAssessment:
        ...


class GenomeDeckService(Protocol):
    async def create_snapshot(self) -> GenomeDeckSnapshot:
        ...

    async def get_node(self, node_id: str) -> GenomeDeckNode:
        ...
