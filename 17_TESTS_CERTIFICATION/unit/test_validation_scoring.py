"""Architecture-stage validation scoring tests."""

from decimal import Decimal

from app.services.validation_scoring import Dimension, score_validation


def test_hard_failure_blocks() -> None:
    result = score_validation(
        dimensions=[
            Dimension("RETURN", Decimal("90"), Decimal("1")),
            Dimension("ROBUSTNESS", Decimal("90"), Decimal("1"), critical=True),
        ],
        hard_failures=("FUTURE_LEAKAGE",),
    )
    assert result.status == "FAIL"


def test_critical_dimension_caps_score() -> None:
    result = score_validation(
        dimensions=[
            Dimension("RETURN", Decimal("95"), Decimal("1")),
            Dimension("ROBUSTNESS", Decimal("60"), Decimal("1"), critical=True),
        ]
    )
    assert result.aggregate_score == Decimal("60")
    assert result.confidence_ceiling == Decimal("60")


def test_pass_result() -> None:
    result = score_validation(
        dimensions=[
            Dimension("RETURN", Decimal("85"), Decimal("1")),
            Dimension("ROBUSTNESS", Decimal("80"), Decimal("1"), critical=True),
        ]
    )
    assert result.status == "PASS"
