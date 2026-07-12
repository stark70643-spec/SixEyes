"""Strategy and Genome service interfaces.

Architecture-stage code only.
"""

from __future__ import annotations

from typing import Protocol

from app.schemas.strategy_genome_contracts import (
    FitnessReport,
    ResearchCampaign,
    StrategyGenome,
)


class CampaignRepository(Protocol):
    async def create(self, campaign: ResearchCampaign) -> None:
        ...

    async def get(self, campaign_id: str) -> ResearchCampaign:
        ...


class GenomeRepository(Protocol):
    async def add(self, genome: StrategyGenome) -> None:
        ...

    async def get(self, genome_id: str) -> StrategyGenome:
        ...


class GenomeEvaluator(Protocol):
    async def evaluate(self, genome: StrategyGenome) -> FitnessReport:
        ...


class StrategyVaultService(Protocol):
    async def propose_vault_entry(self, genome_id: str) -> str:
        ...
