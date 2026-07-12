"""Architecture-stage engine-health tests."""

from decimal import Decimal

from app.services.engine_health import calculate_health


def _dimensions() -> dict[str, Decimal]:
    return {
        "availability": Decimal("0.95"),
        "freshness": Decimal("0.90"),
        "correctness": Decimal("0.90"),
        "latency": Decimal("0.85"),
        "security_health": Decimal("1"),
        "licensing_health": Decimal("1"),
        "dependency_health": Decimal("0.90"),
    }


def test_healthy_engine() -> None:
    dimensions = _dimensions()
    result = calculate_health(
        dimensions=dimensions,
        weights={key: Decimal("1") for key in dimensions},
    )
    assert result.state == "HEALTHY"


def test_critical_dimension_caps_health() -> None:
    dimensions = _dimensions()
    dimensions["licensing_health"] = Decimal("0.30")
    result = calculate_health(
        dimensions=dimensions,
        weights={key: Decimal("1") for key in dimensions},
    )
    assert result.score == Decimal("30.00")
    assert result.state == "BLOCKED"


def test_hard_failure_blocks() -> None:
    dimensions = _dimensions()
    result = calculate_health(
        dimensions=dimensions,
        weights={key: Decimal("1") for key in dimensions},
        hard_failures=("SECURITY_FAILURE",),
    )
    assert result.state == "BLOCKED"
    assert result.score == Decimal("0")
