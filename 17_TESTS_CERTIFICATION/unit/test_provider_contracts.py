"""Architecture-stage provider contract tests."""

from datetime import UTC, datetime

from app.schemas.provider_contracts import (
    Availability,
    CapabilityRecord,
    HealthSnapshot,
    HealthState,
    VerificationStatus,
)


def test_unknown_rights_are_explicit() -> None:
    capability = CapabilityRecord(
        capability_id="cap_001",
        owner_id="provider_001",
        capability_type="LIVE_FUTURES",
        markets=["NQ", "GC"],
        availability=Availability.UNVERIFIED,
        verification_status=VerificationStatus.UNKNOWN,
    )
    assert capability.storage_rights == "UNKNOWN"
    assert capability.research_rights == "UNKNOWN"


def test_health_snapshot_is_time_bounded() -> None:
    snapshot = HealthSnapshot(
        component_id="provider_001",
        component_type="PROVIDER",
        state=HealthState.HEALTHY,
        observed_at=datetime.now(UTC),
    )
    assert snapshot.observed_at.tzinfo is not None
