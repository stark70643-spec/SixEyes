"""Architecture-stage alpha-decay tests."""

from decimal import Decimal

from app.services.alpha_decay import DecayDimension, assess_decay


def test_low_decay_is_healthy() -> None:
    result = assess_decay(
        dimensions=[
            DecayDimension("EXPECTANCY", Decimal("10"), Decimal("1")),
        ],
        baseline_survivability=Decimal("90"),
    )
    assert result.state == "HEALTHY"


def test_critical_decay_quarantines() -> None:
    result = assess_decay(
        dimensions=[
            DecayDimension("DATA", Decimal("85"), Decimal("1"), critical=True),
            DecayDimension("EXPECTANCY", Decimal("20"), Decimal("1")),
        ],
        baseline_survivability=Decimal("90"),
    )
    assert result.state == "QUARANTINED"
    assert result.recommended_action == "BLOCK_NEW_PRODUCTION"


def test_decay_reduces_survivability() -> None:
    result = assess_decay(
        dimensions=[
            DecayDimension("EXPECTANCY", Decimal("40"), Decimal("1")),
        ],
        baseline_survivability=Decimal("80"),
    )
    assert result.survivability_score == Decimal("40")
