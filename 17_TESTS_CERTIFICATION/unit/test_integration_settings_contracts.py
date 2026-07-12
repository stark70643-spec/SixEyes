"""Architecture-stage Integration Settings contract tests."""

from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.schemas.integration_settings_contracts import (
    CapabilityRoute,
    ComponentStatus,
    CredentialMetadata,
    CredentialStatus,
    IntegrationRecommendation,
    PluginInstance,
)


def test_valid_credential_requires_validation_time() -> None:
    with pytest.raises(ValidationError):
        CredentialMetadata(
            credential_reference="CRED-1",
            owner_scope="USER",
            provider_or_model="Provider",
            credential_type="API_KEY",
            secret_field_names=["api_key"],
            status=CredentialStatus.VALID,
            created_at=datetime.now(UTC),
            validation_state="PASS",
            allowed_capabilities=["CAP"],
            allowed_environments=["PROD"],
        )


def test_active_plugin_requires_entitlement_and_license() -> None:
    now = datetime.now(UTC)
    with pytest.raises(ValidationError):
        PluginInstance(
            plugin_instance_id="PI-1",
            plugin_definition_id="PD-1",
            display_name="Plugin",
            environment="PROD",
            status=ComponentStatus.ACTIVE,
            configuration_reference="CFG-1",
            capability_statuses=[],
            health_state="HEALTHY",
            entitlement_state="INVALID",
            licensing_state="VALID",
            cost_state="KNOWN",
            last_verified_at=now,
        )


def test_active_route_requires_credential() -> None:
    with pytest.raises(ValidationError):
        CapabilityRoute(
            route_id="R-1",
            capability_id="CAP-1",
            market="CME",
            environment="PROD",
            route_type="PRIMARY",
            plugin_instance_id="PI-1",
            status="ACTIVE",
            selection_policy_id="P-1",
            requirements={},
            health_state="HEALTHY",
            entitlement_state="VALID",
            licensing_state="VALID",
            credential_state="MISSING",
            last_verified_at=datetime.now(UTC),
        )


def test_ai_summary_requires_model_route() -> None:
    now = datetime.now(UTC)
    with pytest.raises(ValidationError):
        IntegrationRecommendation(
            recommendation_id="REC-1",
            recommendation_type="ADD_PLUGIN",
            target_capability_or_role="LIVE_DATA",
            current_state={},
            recommended_option_ids=["P-1"],
            ranking=[],
            deterministic_reasons=["missing"],
            ai_summary="Use P-1",
            benefits=[],
            drawbacks=[],
            cost_impact={},
            license_impact={},
            security_impact={},
            migration_impact={},
            unknowns=[],
            confidence=Decimal("0.8"),
            status="PROPOSED",
            created_at=now,
            expires_at=now + timedelta(days=1),
        )
