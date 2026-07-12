"""Architecture-stage evidence-trust tests."""

from decimal import Decimal

from app.services.evidence_trust import (
    TrustDimensions,
    TrustPenalties,
    assess_trust,
)


def _dimensions() -> TrustDimensions:
    return TrustDimensions(
        source_quality=Decimal("0.95"),
        freshness=Decimal("0.90"),
        integrity=Decimal("1"),
        methodology_quality=Decimal("0.90"),
        provenance_completeness=Decimal("0.85"),
        reproducibility=Decimal("0.90"),
        licensing_validity=Decimal("1"),
        security_validity=Decimal("1"),
    )


def test_score_is_conservative_minimum() -> None:
    result = assess_trust(
        dimensions=_dimensions(),
        penalties=TrustPenalties(),
        minimum_trust=Decimal("0.80"),
        required=True,
    )
    assert result.score == Decimal("0.85")
    assert result.usable is True


def test_penalties_reduce_score() -> None:
    result = assess_trust(
        dimensions=_dimensions(),
        penalties=TrustPenalties(
            conflict_penalty=Decimal("0.10"),
            drift_penalty=Decimal("0.05"),
        ),
        minimum_trust=Decimal("0.80"),
        required=True,
    )
    assert result.score == Decimal("0.70")
    assert result.usable is False


def test_missing_required_evidence_is_unusable() -> None:
    result = assess_trust(
        dimensions=_dimensions(),
        penalties=TrustPenalties(),
        minimum_trust=Decimal("0.80"),
        required=True,
        available=False,
    )
    assert result.level == "UNAVAILABLE"
    assert result.usable is False


def test_rejected_evidence_is_zero() -> None:
    result = assess_trust(
        dimensions=_dimensions(),
        penalties=TrustPenalties(),
        minimum_trust=Decimal("0.80"),
        required=False,
        rejected=True,
    )
    assert result.score == Decimal("0")
    assert result.level == "REJECTED"
