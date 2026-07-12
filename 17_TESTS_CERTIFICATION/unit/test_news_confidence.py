"""Architecture-stage News confidence tests."""

from decimal import Decimal

from app.services.news_confidence import (
    ConfidenceInputs,
    conservative_confidence,
)


def test_confidence_is_bounded_by_minimum_input() -> None:
    result = conservative_confidence(
        ConfidenceInputs(
            source_authority=Decimal("0.9"),
            original_source_quality=Decimal("0.8"),
            independence_quality=Decimal("0.6"),
            timestamp_quality=Decimal("1"),
            source_health=Decimal("0.7"),
        )
    )
    assert result == Decimal("0.6")


def test_conflict_penalty_reduces_confidence() -> None:
    result = conservative_confidence(
        ConfidenceInputs(
            source_authority=Decimal("0.9"),
            original_source_quality=Decimal("0.8"),
            independence_quality=Decimal("0.8"),
            timestamp_quality=Decimal("1"),
            source_health=Decimal("0.9"),
            conflict_penalty=Decimal("0.2"),
        )
    )
    assert result == Decimal("0.6")
