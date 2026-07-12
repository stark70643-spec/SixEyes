"""Architecture-stage Signal QA tests."""

from app.services.signal_qa import Check, aggregate_checks


def test_critical_failure_fails() -> None:
    result = aggregate_checks([
        Check(
            check_id="rr",
            passed=False,
            critical=True,
            reason_code="RR_BELOW_ONE",
        )
    ])
    assert result.result == "FAIL"


def test_warning_yields_pass_with_warnings() -> None:
    result = aggregate_checks([
        Check(
            check_id="options",
            passed=True,
            critical=False,
            reason_code="OK",
            warning="OPTIONS_PARTIAL",
        )
    ])
    assert result.result == "PASS_WITH_WARNINGS"


def test_all_pass() -> None:
    result = aggregate_checks([
        Check(
            check_id="geometry",
            passed=True,
            critical=True,
            reason_code="OK",
        )
    ])
    assert result.result == "PASS"
