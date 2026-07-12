"""Architecture-stage drift monitoring tests."""

from decimal import Decimal

from app.services.drift_monitoring import classify_relative_drift


def test_low_drift_monitors() -> None:
    result = classify_relative_drift(
        baseline=Decimal("100"),
        current=Decimal("110"),
    )
    assert result.severity == "LOW"
    assert result.recommended_runtime_action == "MONITOR"


def test_high_drift_pauses() -> None:
    result = classify_relative_drift(
        baseline=Decimal("100"),
        current=Decimal("150"),
    )
    assert result.severity == "HIGH"
    assert result.recommended_runtime_action == "PAUSE_SCOPE"


def test_zero_baseline_is_unknown() -> None:
    result = classify_relative_drift(
        baseline=Decimal("0"),
        current=Decimal("10"),
    )
    assert result.severity == "UNKNOWN"
    assert result.relative_change is None
