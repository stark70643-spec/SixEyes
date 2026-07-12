"""Options and Dealer Intelligence service interfaces.

Architecture-stage code only.
"""

from __future__ import annotations

from typing import Protocol

from app.schemas.options_contracts import (
    DealerScenarioAssessment,
    OptionChainSnapshot,
)


class OptionContractResolver(Protocol):
    async def resolve(self, provider_symbol: str) -> str:
        """Return canonical option_contract_id or raise a typed conflict."""
        ...


class OptionChainNormalizer(Protocol):
    async def normalize(self, provider_payload_reference: str) -> OptionChainSnapshot:
        ...


class OptionAnalyticsEngine(Protocol):
    async def calculate(self, chain: OptionChainSnapshot) -> str:
        """Return an option analytics artifact ID."""
        ...


class DealerScenarioEngine(Protocol):
    async def evaluate(
        self,
        analytics_snapshot_id: str,
        assumption_class: str,
    ) -> DealerScenarioAssessment:
        ...
