"""Integrations, AI Models, Credential, Routing, and Recommendation interfaces."""

from __future__ import annotations

from typing import Protocol

from app.schemas.integration_settings_contracts import (
    AIModelProfile,
    Capability,
    CapabilityRoute,
    CredentialMetadata,
    IntegrationRecommendation,
    PluginInstance,
)


class CapabilityRepository(Protocol):
    async def get(self, capability_id: str) -> Capability:
        ...


class PluginInstanceRepository(Protocol):
    async def get(self, plugin_instance_id: str) -> PluginInstance:
        ...


class AIModelRegistry(Protocol):
    async def get(self, model_profile_id: str) -> AIModelProfile:
        ...


class CredentialVaultMetadataService(Protocol):
    async def get_metadata(
        self,
        credential_reference: str,
    ) -> CredentialMetadata:
        ...


class CapabilityRoutingService(Protocol):
    async def resolve(self, capability_id: str) -> CapabilityRoute:
        ...


class RecommendationService(Protocol):
    async def recommend(
        self,
        target_capability_or_role: str,
    ) -> IntegrationRecommendation:
        ...
