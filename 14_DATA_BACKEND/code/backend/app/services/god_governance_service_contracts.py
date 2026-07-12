"""God Engine, Governance, and Runtime Control service interfaces."""

from __future__ import annotations

from typing import Protocol

from app.schemas.god_governance_contracts import (
    DriftAlert,
    EngineHealthSnapshot,
    EvidenceTrustAssessment,
    GodDecision,
    RuntimeDirective,
)


class EvidenceTrustService(Protocol):
    async def assess(self, evidence_id: str) -> EvidenceTrustAssessment:
        ...


class EngineHealthService(Protocol):
    async def get_capability_health(
        self,
        scope_type: str,
        scope_id: str,
        capability: str,
    ) -> EngineHealthSnapshot:
        ...


class GodDecisionService(Protocol):
    async def evaluate(self, signal_candidate_id: str) -> GodDecision:
        ...


class RuntimeControlService(Protocol):
    async def activate(self, directive: RuntimeDirective) -> None:
        ...

    async def release(self, directive_id: str) -> None:
        ...


class DriftMonitoringService(Protocol):
    async def evaluate(self, scope_id: str) -> list[DriftAlert]:
        ...
