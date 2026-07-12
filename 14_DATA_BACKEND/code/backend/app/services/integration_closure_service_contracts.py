"""Stage 16 integration-closure service interfaces."""

from __future__ import annotations
from typing import Protocol

from app.schemas.integration_closure_contracts import (
    CanonicalEventEnvelope,
    PageContract,
    ServiceDefinition,
    SystemReadinessReport,
)


class ServiceRegistry(Protocol):
    async def get(self, service_id: str) -> ServiceDefinition: ...
    async def list_all(self) -> list[ServiceDefinition]: ...


class EventPublisher(Protocol):
    async def publish(self, envelope: CanonicalEventEnvelope) -> None: ...


class PageContractRegistry(Protocol):
    async def get(self, page_id: str) -> PageContract: ...


class ReadinessService(Protocol):
    async def assess(self, environment: str, release_id: str) -> SystemReadinessReport: ...
