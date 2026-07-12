"""MIP service interfaces.

Architecture-stage code only.
"""

from __future__ import annotations

from typing import Protocol

from app.schemas.mip_contracts import (
    InstitutionalAssessment,
    MarketContext,
    MarketState,
)


class MarketStateBuilder(Protocol):
    async def build(self, instrument: str, contract_id: str) -> MarketState:
        ...


class MarketContextBuilder(Protocol):
    async def build(self, state: MarketState) -> MarketContext:
        ...


class InstitutionalIntelligenceBuilder(Protocol):
    async def build(
        self,
        state: MarketState,
        context: MarketContext,
    ) -> InstitutionalAssessment:
        ...
