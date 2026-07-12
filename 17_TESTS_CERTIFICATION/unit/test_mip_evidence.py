"""Architecture-stage MIP evidence propagation tests."""

from datetime import UTC, datetime, timedelta

from app.schemas.mip_contracts import (
    CertificationState,
    EvidenceEnvelope,
    FreshnessState,
    ProviderHealthState,
    QualityState,
)
from app.services.mip_evidence import evaluate_evidence


def _evidence(
    evidence_id: str,
    *,
    confidence: float = 0.8,
    quality: QualityState = QualityState.PASS,
    freshness: FreshnessState = FreshnessState.FRESH,
    health: ProviderHealthState = ProviderHealthState.HEALTHY,
    warnings: list[str] | None = None,
) -> EvidenceEnvelope:
    now = datetime.now(UTC)
    return EvidenceEnvelope(
        evidence_id=evidence_id,
        evidence_type="TEST",
        evidence_class="MEASURED",
        source_component="test",
        instrument="NQ",
        event_time=now,
        created_at=now,
        fresh_until=now + timedelta(minutes=1),
        confidence=confidence,
        quality_state=quality,
        provider_health_state=health,
        freshness_state=freshness,
        verification_state="VERIFIED",
        warnings=warnings or [],
        conflicts=[],
        negative_evidence=[],
        source_lineage=["SRC-1"],
    )


def test_missing_required_evidence_rejects() -> None:
    decision = evaluate_evidence([], required_evidence_ids={"EV-1"})
    assert decision.certification_state == CertificationState.REJECTED


def test_failed_quality_rejects() -> None:
    decision = evaluate_evidence(
        [_evidence("EV-1", quality=QualityState.FAIL)],
        required_evidence_ids={"EV-1"},
    )
    assert decision.certification_state == CertificationState.REJECTED


def test_stale_required_evidence_is_stale() -> None:
    decision = evaluate_evidence(
        [_evidence("EV-1", freshness=FreshnessState.STALE)],
        required_evidence_ids={"EV-1"},
    )
    assert decision.certification_state == CertificationState.STALE


def test_warning_produces_certified_with_warnings() -> None:
    decision = evaluate_evidence(
        [_evidence("EV-1", warnings=["Minor sequence gap"])],
        required_evidence_ids={"EV-1"},
    )
    assert decision.certification_state == CertificationState.CERTIFIED_WITH_WARNINGS


def test_confidence_ceiling_is_minimum_required_input() -> None:
    decision = evaluate_evidence(
        [_evidence("EV-1", confidence=0.9), _evidence("EV-2", confidence=0.6)],
        required_evidence_ids={"EV-1", "EV-2"},
    )
    assert decision.confidence_ceiling == 0.6
