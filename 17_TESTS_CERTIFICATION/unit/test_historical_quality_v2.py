"""Architecture-stage historical quality tests."""

from app.services.historical_quality import Check, aggregate_quality


def test_critical_failure_fails() -> None:
    result = aggregate_quality([
        Check("checksum", "FAIL", "CRITICAL", 1),
        Check("coverage", "PASS", "HIGH", 1),
    ])
    assert result.state == "FAIL"
    assert result.critical_failure is True


def test_warning_propagates() -> None:
    result = aggregate_quality([
        Check("coverage", "WARNING", "MODERATE", 1),
        Check("schema", "PASS", "HIGH", 1),
    ])
    assert result.state == "PASS_WITH_WARNINGS"
    assert "coverage" in result.warnings


def test_no_checks_is_unknown() -> None:
    result = aggregate_quality([])
    assert result.state == "UNKNOWN"
